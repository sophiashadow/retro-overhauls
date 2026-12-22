#!/usr/bin/env python3
"""
Castlevania: Aria of Sorrow (USA) - Hunter's Edition (Full Custom Overhaul)
============================================================================
Verified binary targets (USA v1.0, 8,388,608 bytes):
  1. Devanj Luck Statfix Patch (from abyssonym/aos_rando):
       - 0x0684D2 (Soul drop RNG): Luck >> 2 lowers denominator (4x stronger!)
         AND adds (Luck >> 4) directly to soul drop numerator!
       - 0x0685A4 (Item drop RNG): Luck >> 2 lowers denominator (4x stronger!)
         AND adds (Luck >> 3) directly to item drop numerator!
       - 0x021580 (Stat fix): minimum bonus byte fix (00 23 -> 04 23).
  2. Monster Table @ 0x0E9644 (113 entries, 36 B stride):
       - Soul rarity byte (+18): lower = more common.
           >= 120 -> 18, 60..119 -> 15, 30..59 -> 12,
           15..29 -> 9, 8..14 -> 6, 1..7 -> min(v, 5)
       - Item drop rarity byte (+21): lower = more common.
           >= 25 -> 12, 15..24 -> 10, 1..14 -> max(4, v - 3)
       - EXP (+16, uint16): +30% XP across all enemies with xp > 0 (capped 65000).
  3. Hammer's Shop / Item Price Rebalance:
       - Consumables @ 0x505B3C (32 entries, 16 B stride, price u32 @ +4)
       - Weapons     @ 0x505D3C (59 entries, 28 B stride, price u32 @ +4)
       - Armor/Acc   @ 0x5063B0 (45 entries, 20 B stride, price u32 @ +4)
       - Soul Eater Ring (armor[40], id=0x0083): 300,000G -> 30,000G!
       - All other items >= 500G: 40% off (rounded to nearest 50G, min 100G).
  4. Equipment INT Boost (from aos_rando 'int' mode for smoother spell builds).
"""
import argparse
import hashlib
import os
import struct
import urllib.request


def build_rom(src_path: str, out_path: str, log_path: str | None = None, fetch_names: bool = True) -> None:
    with open(src_path, "rb") as f:
        rom = bytearray(f.read())

    assert len(rom) == 8_388_608, f"Unexpected ROM size: {len(rom)} (expected 8,388,608)"
    src_sha1 = hashlib.sha1(rom).hexdigest()

    log = [
        "Castlevania: Aria of Sorrow (USA) - Hunter's Edition",
        "=" * 60,
        f"Source SHA-1: {src_sha1}",
        "",
    ]

    item_names = {}
    if fetch_names:
        try:
            txt = urllib.request.urlopen(
                "https://raw.githubusercontent.com/abyssonym/aos_rando/master/tables/item_names.txt",
                timeout=8,
            ).read().decode("utf-8", errors="replace")
            for line in txt.splitlines():
                line = line.strip()
                if not line or " " not in line:
                    continue
                k, v = line.split(" ", 1)
                try:
                    item_names[int(k, 16)] = v.strip()
                except ValueError:
                    pass
        except Exception:
            pass

    # 1. Verify & apply Devanj Luck/Statfix patch
    statfix = [
        (0x021580, bytes.fromhex("0023"),             bytes.fromhex("0423"),             "INT/Stat calc base fix"),
        (0x0684D2, bytes.fromhex("0004001520380c1a"), bytes.fromhex("80100c1a80102d18"), "Soul drop Luck scaling fix (4x stronger + numerator bonus)"),
        (0x0685A4, bytes.fromhex("0004001510380c1a"), bytes.fromhex("80100c1a40102d18"), "Item drop Luck scaling fix (4x stronger + numerator bonus)"),
    ]
    log.append("1. ASSEMBLY PATCHES (DEVANJ LUCK & STAT FIX):")
    for off, expected, patch, desc in statfix:
        actual = bytes(rom[off : off + len(expected)])
        assert actual == expected, f"Mismatch at {off:#x}: got {actual.hex()}, expected {expected.hex()}"
        rom[off : off + len(patch)] = patch
        log.append(f"   {off:#08x}: {expected.hex()} -> {patch.hex()}  ({desc})")
    log.append("")

    # 2. Monster Table @ 0x0E9644 (113 entries, 36 B stride)
    mon_base, mon_count, mon_stride = 0x0E9644, 113, 36
    soul_changed = drop_changed = xp_changed = 0
    mon_lines = []

    for i in range(mon_count):
        off = mon_base + i * mon_stride
        cd, rd, hp, mp, xp = struct.unpack_from("<HHHHH", rom, off + 8)
        soul_r = rom[off + 18]
        item_r = rom[off + 21]

        if soul_r >= 120:
            new_soul_r = 18
        elif soul_r >= 60:
            new_soul_r = 15
        elif soul_r >= 30:
            new_soul_r = 12
        elif soul_r >= 15:
            new_soul_r = 9
        elif soul_r >= 8:
            new_soul_r = 6
        elif soul_r >= 1:
            new_soul_r = min(soul_r, 5)
        else:
            new_soul_r = 0

        if item_r >= 25:
            new_item_r = 12
        elif item_r >= 15:
            new_item_r = 10
        elif item_r >= 1:
            new_item_r = max(4, item_r - 3)
        else:
            new_item_r = 0

        new_xp = min(65000, max(xp + 1, int(round(xp * 1.30)))) if xp > 0 else 0

        if new_soul_r != soul_r:
            rom[off + 18] = new_soul_r
            soul_changed += 1
        if new_item_r != item_r:
            rom[off + 21] = new_item_r
            drop_changed += 1
        if new_xp != xp:
            struct.pack_into("<H", rom, off + 16, new_xp)
            xp_changed += 1

        if new_soul_r != soul_r or new_item_r != item_r or new_xp != xp:
            mon_lines.append(
                f"   #{i:3d} HP={hp:4d} | XP {xp:4d}->{new_xp:4d} | SoulRarity {soul_r:3d}->{new_soul_r:2d} | ItemRarity {item_r:2d}->{new_item_r:2d} | drop_c={cd:3d} drop_r={rd:3d}"
            )

    log.append(f"2. MONSTER TABLE (@ 0x0E9644, {mon_count} enemies):")
    log.append(f"   - Soul rarity lowered on {soul_changed} enemies (e.g. 180 -> 18, ~10x better base rate!)")
    log.append(f"   - Item drop rarity lowered on {drop_changed} enemies (e.g. 20 -> 10, ~2x better base rate!)")
    log.append(f"   - Enemy EXP boosted +30% on {xp_changed} enemies (capped at 65,000)")
    log.append("")

    # 3. Shop / Item Prices
    price_changes = []
    tables = [
        ("Consumable", 0x505B3C, 32, 16, 0x200),
        ("Weapon",     0x505D3C, 59, 28, 0x300),
        ("Armor/Acc",  0x5063B0, 45, 20, 0x400),
    ]
    for label, base, count, stride, name_base in tables:
        for i in range(count):
            off = base + i * stride
            iid, _, price = struct.unpack_from("<HHI", rom, off)
            new_price = price
            if label == "Armor/Acc" and i == 40 and iid == 0x0083:
                assert price == 300000, f"Expected Soul Eater Ring 300000, got {price}"
                new_price = 30000
            elif price >= 500:
                new_price = max(100, int(round((price * 0.60) / 50.0)) * 50)
            if new_price != price:
                struct.pack_into("<I", rom, off + 4, new_price)
                nm = item_names.get(name_base + i, f"{label}[{i}]")
                price_changes.append(f"   {label:10s} [{i:2d}] {nm:24s} (id={iid:#06x}): {price:7,d}G -> {new_price:7,d}G")

    log.append(f"3. HAMMER'S SHOP / ITEM PRICES ({len(price_changes)} items rebalanced):")
    log.append("   - Soul Eater Ring: 300,000G -> 30,000G (90% off!)")
    log.append("   - All other items >= 500G: 40% off (rounded to nearest 50G)")
    log.extend(price_changes)
    log.append("")

    # 4. Equipment INT Boost (matching aos_rando verified INT offsets: weapon +14, armor +14)
    int_changes = []
    wpn_int_map = {0x0A: 2, 0x0B: 2, 0x0D: 2, 0x10: 2, 0x25: 3, 0x0F: 4, 0x11: 5}
    arm_int_map = {0x1A: 5, 0x23: 5, 0x11: 10, 0x1B: 10, 0x12: 20}
    for idx, val in sorted(wpn_int_map.items()):
        off = 0x505D3C + idx * 28 + 14
        old = rom[off]
        if old < val:
            rom[off] = val
            int_changes.append(f"   Weapon [{idx:2d}] {item_names.get(0x300 + idx, f'Wpn[{idx}]'):22s}: INT {old} -> {val}")
    for idx, val in sorted(arm_int_map.items()):
        off = 0x5063B0 + idx * 20 + 14
        old = rom[off]
        if old < val:
            rom[off] = val
            int_changes.append(f"   Armor  [{idx:2d}] {item_names.get(0x400 + idx, f'Arm[{idx}]'):22s}: INT {old} -> {val}")

    log.append(f"4. EQUIPMENT INT BOOST ({len(int_changes)} items upgraded for Soul/Spell builds):")
    log.extend(int_changes)
    log.append("")
    log.append("5. MODIFIED ENEMY TABLE (ALL CHANGED ENTRIES):")
    log.extend(mon_lines)

    # Fix GBA header complement check (bytes 0xA0..0xBC -> 0xBD)
    chk = 0
    for b in rom[0xA0:0xBD]:
        chk = (chk - b) & 0xFF
    chk = (chk - 0x19) & 0xFF
    old_chk = rom[0xBD]
    rom[0xBD] = chk

    out_sha1 = hashlib.sha1(rom).hexdigest()
    log.append("")
    log.append(f"GBA Header Checksum (0xBD): {old_chk:#04x} -> {chk:#04x}")
    log.append(f"Output SHA-1: {out_sha1}")

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(rom)

    if log_path:
        os.makedirs(os.path.dirname(os.path.abspath(log_path)), exist_ok=True)
        with open(log_path, "w") as f:
            f.write("\n".join(log) + "\n")

    with open(out_path, "rb") as f:
        rb = f.read()
    assert len(rb) == 8_388_608
    assert hashlib.sha1(rb).hexdigest() == out_sha1

    print(f"OK! Built {out_path}")
    print(f"  Soul rarity lowered: {soul_changed}, Item rarity lowered: {drop_changed}, XP boosted: {xp_changed}")
    print(f"  Shop prices changed: {len(price_changes)}, INT boosted: {len(int_changes)}")
    print(f"  Header checksum: {old_chk:#04x} -> {chk:#04x} | SHA-1: {out_sha1}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Castlevania: Aria of Sorrow (USA) - Hunter's Edition.")
    parser.add_argument("-i", "--input", required=True, help="Path to clean USA v1.0 .gba ROM")
    parser.add_argument("-o", "--output", required=True, help="Path to write patched .gba ROM")
    parser.add_argument("-c", "--changelog", default=None, help="Optional path to write text changelog")
    parser.add_argument("--offline", action="store_true", help="Skip fetching item names from GitHub")
    args = parser.parse_args()
    build_rom(args.input, args.output, args.changelog, fetch_names=not args.offline)


if __name__ == "__main__":
    main()
