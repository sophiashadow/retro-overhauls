# retro-overhauls

Custom ROM-hack patcher scripts, emulator tuning configs (NetherSX2 & RetroArch), CRC-matched `.pnach` patches, unified controller hotkeys, and changelogs — designed for **Android ARM64 (Snapdragon 6 Gen 3)** and Linux.

> **No ROMs, ISOs, CHDs, BIOS files, or save files are included or linked here.** You must supply your own legally dumped game files.

---

## Included Overhauls & Patchers

### Original Patcher Scripts (Run on Your Own ROMs)

| Game | System | Edition | Script | Expected Source ROM |
| :--- | :--- | :--- | :--- | :--- |
| **Castlevania: Aria of Sorrow** | GBA | Hunter's Edition | [`patchers/build_aos_hunters.py`](patchers/build_aos_hunters.py) | USA v1.0 (`8,388,608` B, SHA-1 `abd71fe01ebb201bcc133074db1dd8c5253776c7`) |
| **Vagrant Story** | PS1 | Blood & Steel Edition | [`patchers/build_vs_blood_steel.py`](patchers/build_vs_blood_steel.py) | USA `SLUS-01040` (Mode 2/2352 `.bin`/`.cue`) |

#### What They Do
- **Aria of Sorrow — Hunter's Edition**
  - Applies the **Devanj Luck & Statfix** Thumb ASM patches (`0x021580`, `0x0684D2`, `0x0685A4`) fixing the Luck bug on Soul & Item drops (`4×` stronger denominator reduction + direct numerator bonus).
  - Lowers Soul rarity on `102` enemies (`180 → 18`, ~10× faster base drop rate) and Item rarity on `113` enemies (`20 → 10`).
  - Boosts enemy EXP `+30%` on `110` enemies (capped at `65,000`).
  - Rebalances `96` Hammer shop / item prices (**Soul Eater Ring `300,000G → 30,000G`**; rest `≥500G` 40% off).
  - Upgrades INT on `12` spell/robe/sword/cloak items (`aos_rando` `int` mode).
- **Vagrant Story — Blood & Steel Edition**
  - **Free Teleport** (`BATTLE.PRG @ 44764`: `0 MP`), **Friendly Mana Breaker**, **Perfect Analyze** (`SLUS_010.40 @ 249273`), **5 bonus boss chest Grimoire rewards** (`MAP032/286/277/298/312`).
  - Boosts `343` enemy item/Grimoire drop records across `173` `.MPD` rooms (`1–16→48`, `17–32→64`, `33–63→96`, `64–127→128/255`).
  - Regenerates and verifies PS1 Mode 2 Form 1 **EDC/ECC** checksums (self-tested byte-identical on unmodified sectors before writing).

### Usage (Python 3 stdlib only — zero external dependencies)

```bash
# Castlevania: Aria of Sorrow (USA) -> Hunter's Edition
python3 patchers/build_aos_hunters.py \
  --input "Castlevania - Aria of Sorrow (USA).gba" \
  --output "Castlevania - Aria of Sorrow (USA) (Hunters Edition).gba" \
  --changelog "AoS_Hunters_Changelog.txt"

# Vagrant Story (USA) -> Blood & Steel Edition
python3 patchers/build_vs_blood_steel.py \
  --input "Vagrant Story (USA).bin" \
  --output "Vagrant Story (USA) (Blood & Steel Edition).bin" \
  --cue "Vagrant Story (USA) (Blood & Steel Edition).cue" \
  --changelog "VS_Blood_Steel_Changelog.txt"
```

---

## Documented Setup & Changelogs

Full technical notes and changelogs for all modified games in this setup are in [`docs/Game_Modifications_Guide.md`](docs/Game_Modifications_Guide.md) and [`docs/changelogs/`](docs/changelogs/):

- **Yu-Gi-Oh! Forbidden Memories — Ultimate 722 Edition** (`SLUS-01411`, changelog)
- **Castlevania: SOTN Ultimate v1.5 — Hunter's Edition** (`SLUS-00067`, changelog)
- **Final Fantasy Tactics: The War of the Lions — Lionheart Edition** (`ULUS-10297`, changelog)
- **Tactics Ogre: Let Us Cling Together — One Vision v1.11d** (`ULUS-10565`)
- **Fire Pro Wrestling Returns** (`SLUS-21702`, CRC `63435086`, save pack guide + config)
- **Yu-Gi-Oh! The Duelists of the Roses — Redux II v1.0.2** (`SLUS-20515`, patched CRC `B6590F1C`, Zoom Glitch `.pnach` + config)
- **King of Colosseum II — English v0.2 (All Unlocked)** (`SLPM-65602`, patched CRC `B2B8DD69`, 16:9 `.pnach` + config)

---

## Emulator Configs (`configs/`)

- **`configs/nethersx2/gamesettings/`** — CRC-matched `.ini` profiles (`63435086.ini`, `B2B8DD69.ini`, `B6590F1C.ini`) tuned for Vulkan, `2× Native`, Adaptive deinterlacing (`7`), `HWDownloadMode=3`, and MTVU On.
- **`configs/nethersx2/cheats/`** — CRC-matched `.pnach` files (KoC2 `16:9` True Widescreen, DOTR Redux II Zoom Glitch Fix, optional commented FPWR `16:9`).
- **`configs/retroarch/`** — Per-game `.opt`/`.cfg` overrides for **SwanStation** (`4×` PGXP for 3D titles, `1×` Native for pixel-art SOTN), **PPSSPP** (`1440×816` Vulkan, `2×` xBRZ on Tag Force 3), **mGBA** (GBA color correction + smart interframe blending), and a unified **MC100 / Xbox Wireless Controller (`045e:02fd`)** hotkey snippet (`Select+R2` mapped cleanly to analog trigger axis `+9`).
- **`configs/ppsspp_standalone/`** — Standalone PPSSPP `.ini` templates (`ULES01183`, `ULUS10297`, `ULUS10559`, `ULUS10565`).
- **`configs/shaders/`** — Setup notes pointing to upstream `libretro/slang-shaders` (`crt-easymode`, `lcd3x`, `sharp-bilinear`).

> **Save-state warning:** Never load old emulator save states created on an unmodded ROM into a patched build. Use normal in-game saves (`.srm` / memory card) or start a New Game.

---

## Credits & Upstream Projects

- [`abyssonym/aos_rando`](https://github.com/abyssonym/aos_rando) — *Aria of Sorrow* table definitions, Devanj Luck/Statfix patch, INT boost values, and item name list.
- [`ChaoticBrave/VagrantStoryRandomizer`](https://github.com/ChaoticBrave/VagrantStoryRandomizer) — *Vagrant Story* Zenith QoL patch definitions (`freeTeleport`, `friendlyManabreaker`, `perfectAnalyze`, `bossDrops`).
- [`batzpup/Redux-II-Patch`](https://github.com/batzpup/Redux-II-Patch) — *Yu-Gi-Oh! The Duelists of the Roses — Redux II*.
- [`kactusken/King-of-Colosseum-II-English`](https://github.com/kactusken/King-of-Colosseum-II-English) — *King of Colosseum II* English translation v0.2 & Arapapa `16:9` widescreen `.pnach`.
- [`renanbianchi/sotn-ultimate`](https://github.com/renanbianchi/sotn-ultimate) — *Castlevania: SOTN Ultimate v1.5*.
- [`PCSX2/pcsx2_patches`](https://github.com/PCSX2/pcsx2_patches) — *DOTR* Zoom Glitch Fix (`miseru99`).
- [`libretro/slang-shaders`](https://github.com/libretro/slang-shaders) — Official shader presets (`crt-easymode`, `lcd3x`, `sharp-bilinear`).
- *Tactics Ogre: One Vision* (raics), *FFT WotL Slowdown Fix Mark 2*, and the *Fire Pro Wrestling Returns* community save-pack authors (`DJKM`, `Lord Worm`).

## License

MIT License — see [`LICENSE`](LICENSE). Covers only original scripts, configs, and docs in this repository.
