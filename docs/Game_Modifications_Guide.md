# Complete Game Modifications & Emulation Setup Guide

Reference documentation covering every custom ROM hack, community mod, bug fix, memory card pack, CHD compression, emulator tuning profile, shader, and controller binding applied for **Samsung Galaxy A36 5G (`SM-A366U`, Android 17)** and mirrored to **Lenovo ThinkPad T14 (Linux Mint 22.3 Cinnamon)**.

> **Save-state warning:** Never load old **emulator save states** created on an unmodded/previous ROM version into a newly hacked version — start from a normal **in-game save (`.srm` / memory card)** or a fresh New Game. All original ROMs and saves were kept untouched or backed up before modifying anything.

---

## Quick Library Overview

| Game | System | Serial / CRC | Modification Type | Size | Phone Path |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Yu-Gi-Oh! Forbidden Memories - Ultimate 722 Edition** | PS1 | `SLUS-01411` | Custom ROM hack (base: 15 Card Mod) + CHD | `144 MB` | `/sdcard/Games/PS1/Yu-Gi-Oh! Forbidden Memories - Ultimate 722 Edition.chd` |
| **Castlevania: SOTN Ultimate v1.5 - Hunter's Edition** | PS1 | `SLUS-00067` | Custom ROM hack (base: SOTN Ultimate v1.5) + CHD | `507 MB` | `/sdcard/Games/PS1/SOTN Ultimate v1.5 - Hunters Edition.chd` |
| **Final Fantasy Tactics: The War of the Lions (Lionheart Edition)** | PSP | `ULUS-10297` | Custom ROM hack (base: Slowdown Fix Mark 2) + CHD | `200 MB` | `/sdcard/Games/PSP/Final Fantasy Tactics - The War of the Lions (USA) (Lionheart Edition).chd` |
| **Tactics Ogre: Let Us Cling Together (One Vision v1.11d)** | PSP | `ULUS-10565` | One Vision v1.11d + DataInstall Fix USA + CHD | `1.1 GB` | `/sdcard/Games/PSP/Tactics Ogre - Let Us Cling Together (USA) (One Vision v1.11d).chd` |
| **Fire Pro Wrestling Returns (USA)** | PS2 | `SLUS-21702` / `63435086` | 15 verified `.ps2` packs + NetherSX2 config + CHD (`createcd`) | `628 MB` | `/sdcard/Games/PS2/Fire Pro Wrestling Returns (USA).chd` |
| **Castlevania - Symphony of the Night (USA)** | PS1 | Vanilla USA | Broken 2001 `.cue` path fix + CHD + SwanStation config | `367 MB` | `/sdcard/Games/PS1/Castlevania - Symphony of the Night (USA).chd` |
| **Yu-Gi-Oh! Forbidden Memories - 15 Card Mod** | PS1 | `SLUS-01411` | Preserved original mod + CHD + SwanStation config | `144 MB` | `/sdcard/Games/PS1/Yu-Gi-Oh! Forbidden Memories - 15 Card Mod.chd` |
| **Z.H.P. - Unlosing Ranger vs. Darkdeath Evilman (USA)** | PSP | `ULUS-10559` | CHD (`createdvd`) + PPSSPP `.opt` tuning | `457 MB` | `/sdcard/Games/PSP/Z.H.P. - Unlosing Ranger vs. Darkdeath Evilman (USA) (En,Ja).chd` |
| **Yu-Gi-Oh! GX - Tag Force 3 (Europe)** | PSP | `ULES-01183` | CHD (`createdvd`) + PPSSPP `.opt` (2× xBRZ + Deposterize) | `1.2 GB` | `/sdcard/Games/PSP/Yu-Gi-Oh! GX - Tag Force 3 (Europe) (En,Fr,De,Es,It).chd` |
| **GBA Pokémon ROMs** (Emerald Rogue EX v2.1.1, Unbound v2.1.1.1, FireRed) | GBA | — | Organized + `mGBA.opt` color correction + `lcd3x` shader | Unchanged | `/sdcard/Games/GBA/` |
| **Pokémon Renegade Platinum** | NDS | — | Organized into NDS folder | Unchanged | `/sdcard/Games/NDS/` |
| **Castlevania: Aria of Sorrow — Hunter's Edition** | GBA | USA v1.0 | Custom ROM hack (Luck fix + souls + drops + shop + INT + XP) | `8.0 MB` | `/sdcard/Games/GBA/Castlevania - Aria of Sorrow (USA) (Hunters Edition).gba` |
| **Vagrant Story — Blood & Steel Edition** | PS1 | `SLUS-01040` | Custom ROM hack (Zenith QoL + 343 boosted drops) + CHD | `91 MB` | `/sdcard/Games/PS1/Vagrant Story (USA) (Blood & Steel Edition).chd` |
| **Yu-Gi-Oh! The Duelists of the Roses — Redux II v1.0.2** | PS2 | `SLUS-20515` / `B6590F1C` | Redux II overhaul + Zoom Glitch `.pnach` + CHD (`createcd`) | `950 MB` | `/sdcard/Games/PS2/Yu-Gi-Oh! The Duelists of the Roses (Redux II).chd` |
| **King of Colosseum II — English v0.2 (All Unlocked)** | PS2 | `SLPM-65602` / `B2B8DD69` | Full English + All Unlocked + 16:9 `.pnach` + CHD (`createcd`) | `1.9 GB` | `/sdcard/Games/PS2/King of Colosseum II (English) (All Unlocked).chd` |

---

## 1. Yu-Gi-Oh! Forbidden Memories — Ultimate 722 Edition

- **System / Serial:** PS1 (`SLUS-01411`)
- **Laptop output:** `<home>/fm_romhack/out/Yu-Gi-Oh! Forbidden Memories - Ultimate 722 Edition.chd` (`144 MB`, `150,850,425` B, 28.0% ratio from `539,010,432` B)
- **Raw changelog:** `docs/changelogs/Ultimate_722_Changelog.txt`
- **Original untouched:** `Yu-Gi-Oh! Forbidden Memories - 15 Card Mod.chd` (`144 MB`)
- **Patched file inside ISO:** `WA_MRG.MRG` (ISO LBA `10102`, `37,748,736` B)

### What Was Changed & What It Does

1. **15-Card Drop Mod (preserved from base):**
   - You win **15 cards per victory** instead of 1 (and 15 instead of 5 across all 7 rank blocks at sectors `16121, 16356, 16591, 16826, 17061, 17296, 17531`; loop cap `6 → 16`). Eliminates hours of grinding while still letting you build your deck through duels.

2. **All 722/722 Cards Legitimately Droppable (up from 640/722):**
   - All **82 previously unobtainable cards** were added thematically into 45 duelist pools (`0xE9B000 + 0x1800 * i`, offsets `+0x5B4` S/A-Pow, `+0xB68` B/C/D, `+0x111C` S/A-Tec). Every single one of the **117 drop pools** sums cleanly to `2048/2048`.
   - **Notable additions by category:**
     - **Signature Bosses & Fusions:** `Blue-eyes Ultimate Dragon` (#380 → Seto 3rd 64, Kaiba 48, Duel Master K 64), `Gate Guardian` (#374 → Labyrinth Mage 64, Heishin 2nd 48, Duel Master K 48), `B. Skull Dragon` (#217 → Seto 2nd 64, Seto 3rd 48, Nitemare 48), `Black Luster Soldier` (#364 → Yami Bakura 56, DarkNite 48, Duel Master K 48), `Magician of Black Chaos` (#722 → DarkNite 56, Nitemare 48, Yami Bakura 48), `Dark Magic Ritual` (#721 → DarkNite 56, Yami Bakura 48, Isis 48), `Cosmo Queen` (#708 → DarkNite 64, Isis 48).
     - **Anime Icons & Moth Line:** `Summoned Skull` (#22 → Yami Bakura 72, Guardian Neku 64, Jono 48), `Thousand Dragon` (#69 → Jono 72, Jono 2nd 64), `Gaia the Dragon Champion` (#37 → Mountain Mage 64, Meadow Mage 56), `Harpie Lady` (#62) / `Harpie Lady Sisters` (#63) / `Elegant Egotist` (#318) → Mai Valentine (+ Atenza/Isis), `Perfectly Ultimate Great Moth` (#67) + `Petit Moth`/`Larvae Moth`/`Great Moth`/`Cocoon of Evolution` → Weevil Underwood (+ Anubisius/Duel Master K).
     - **Exodia & Walls:** `Right Leg` (#17) and `Left Leg of the Forbidden One` (#18) → Simon Muran 48, Shadi 48, Duel Master K 48 (making Exodia completable without passwords/cheats); `Millennium Shield` (#362 → Labyrinth Mage 64, Shadi 48), `Wall Shadow` (#369 → Labyrinth Mage 72 / 48).
     - **Staple Magic/Trap Additions:** `Swords of Revealing Light` (#348 → Isis 72, Pegasus 64), `Shadow Spell` (#669 → Pegasus 64), `Reverse Trap` (#689 → Pegasus 64), `Gate Guardian Ritual` (#667), `Black Luster Ritual` (#670), `Javelin Beetle Pact` (#696) → DarkNite 64 (and Duel Master K 36 mirror).
     - **Other Previously Missing Monsters (all now droppable):** `Winged Dragon #1`, `Rock Ogre Grotto #1`, `Armored Lizard`, `Hercules Beetle`, `Great White`, `Tiger Axe`, `Rabid Horseman`, `Wodan the Resident of the Forest`, `Nekogal #1`, `Tao the Chanter`, `Dark Artist`, `Sonic Maid`, `Yaranzo`, `Kanan the Swordmistress`, `Takriminos`, `Stuffed Animal`, `Megasonic Eye`, `Super War-lion`, `Yamadron`, `Seiyaryu`, `Three-legged Zombies`, `Zera The Mant`, `Flying Penguin`, `Fairy's Gift`, `Fiend's Mirror`, `Magician of Faith`, `Goddess of Whim`, `Barrel Lily`, `Kattapillar`, `Mega Thunderball`, `Hane-Hane`, `Skelgon`, `Lava Battleguard`, `Tyhone #2`, `Needle Worm`, `Fairy Dragon`, `Witch's Apprentice`, `Acid Crawler`, `Flame Viper`, `Performance of Sword`, `Hungry Burger`, `Sengenjin`, `Skull Guardian`, `Tri-horned Dragon`, `Serpent Night Dragon`, `Chakra`, `Crab Turtle`, `Mikazukinoyaiba`, `Psycho-Puppet`, `Garma Sword`, `Javelin Beetle`, `Fortress Whale`, `Dokurorider`, `Mask of Shine & Dark`.
   - **Duel Master K Mirror Entries (9):** `Gate Guardian Ritual`, `Shadow Spell`, `Black Luster Ritual`, `Reverse Trap`, `Javelin Beetle Pact`, `Sengenjin`, `Skull Guardian`, `Tri-horned Dragon`, `Serpent Night Dragon` (each at `36/2048` in Duel Master K's pool).
   - **10 Staple/Boss Drop Boosts (11 pool entries):**
     - `Megamorph` (#657) → Heishin 2nd (S/A-Tec `72/2048`)
     - `Raigeki` (#337) → Heishin 2nd (S/A-Tec `72/2048`)
     - `Harpie's Feather Duster` (#672) → Seto 3rd (S/A-Tec `72/2048`)
     - `Bright Castle` (#668) → Pegasus (S/A-Tec `64/2048`)
     - `Dark Magician` (#35) → Meadow Mage (S/A-Pow `72/2048`)
     - `Meteor B. Dragon` (#713) → Seto 2nd (`64/2048`) & Meadow Mage (`56/2048`)
     - `Blue-eyes White Dragon` (#1) → Seto 3rd (S/A-Pow `72/2048`)
     - `Red-eyes B. Dragon` (#82) → Jono (S/A-Pow `72/2048`)
     - `Twin-headed Thunder Dragon` (#613) → Nitemare (S/A-Pow `64/2048`)
     - `Metalmorph` (#658) → Bandit Keith (S/A-Tec `64/2048`)

3. **Starchip Shop Economy Rebalance (`0xFB9808`, `722 × 8` B):**
   - **714/722 cards repriced**, removing all **122** `≥100,000` (`999,999`) Starchip walls.
   - **All 722/722 BCD passwords verified byte-identical to vanilla.**

   | Card Tier | New Starchip Cost |
   | :--- | :--- |
   | Monsters `< 1000` ATK | `5` |
   | Monsters `1000–1399` ATK | `15` |
   | Monsters `1400–1799` ATK | `25` |
   | Monsters `1800–2199` ATK | `40` |
   | Monsters `2200–2599` ATK | `70` |
   | Monsters `2600–2999` ATK | `110` |
   | Monsters `3000–3499` ATK | `180` |
   | Monsters `3500+` ATK | `250` |
   | Standard Magic / Equip | `25` |
   | Standard Traps | `35` |
   | Rituals | `50` |
   | `Harpie's Feather Duster`, `Bright Castle`, `Metalmorph`, `Widespread Ruin`, `Acid Trap Hole`, `Shadow Spell` | `65` |
   | `Raigeki`, `Megamorph`, `Swords of Revealing Light`, `Dark Hole` | `80` |

4. **Custom 40-Card Anime Fusion-Ready Starter Deck:**
   - Written identically to both `WA_MRG` copies (`0xF92BD4` and `0xFBDBD4`, each row summing to `2048`). Replaces slow low-ATK vanilla junk with iconic fusion pieces, strong early beaters, and real anime spells/traps:
     - **12×** fodder: `Baby Dragon`, `Time Wizard`, `Kuriboh`, `Koumori Dragon`, `Lesser Dragon`, `Wicked Worm Beast`, `Blackland Fire Dragon`, `Petit Dragon`, `Mystical Elf`, `Feral Imp`, `Sangan`, `Mushroom Man`
     - **12×** Dragon/Thunder/Warrior/Spellcaster engines: `Two-headed King Rex`, `Crawling Dragon`, `Dragon Statue`, `Kaminarikozou`, `Mega Thunderball`, `Electric Lizard`, `Kaminari Attack`, `Beaver Warrior`, `Celtic Guardian`, `Ryu-kishin Powered`, `Flame Manipulator`, `Mystic Clown`
     - **8×** favorites: `Curse of Dragon`, `Gaia the Fierce Knight`, `Dragon Zombie`, `La Jinn the Mystical Genie`, `Dark Elf`, `Battle Ox`, `Judge Man`, `Flame Swordsman`
     - **4×** aces: `Dark Magician`, `Summoned Skull`, `Red-eyes B. Dragon`, `Blue-eyes White Dragon`, `Meteor Dragon`, `Thousand Dragon`
     - **1×** board wipe/stall: `Raigeki`, `Dark Hole`, `Swords of Revealing Light`
     - **1×** field spell: `Mountain`, `Yami`, `Sogen`, `Umi`, `Forest`, `Wasteland`
     - **2×** equip/trap: `Dragon Treasure`, `Dark Energy`, `Electro-whip`, `Bright Castle`, `Legendary Sword`, `Widespread Ruin`, `Kunai with Chain`, `Metalmorph`

- **Verification:** 87 PS1 Mode 2 Form 1 sectors regenerated & passed EDC/ECC read-back check; `chdman verify` raw + overall SHA-1 passed.

---

## 2. Castlevania: SOTN Ultimate v1.5 — Hunter's Edition

- **System / Serial:** PS1 (`SLUS-00067`)
- **Laptop output:** `<home>/sotn_romhack/out/SOTN Ultimate v1.5 - Hunters Edition.chd` (`507 MB`, `531,504,511` B, 71.3% ratio from `744,691,392` B)
- **Raw changelog:** `docs/changelogs/SOTN_Ultimate_Hunters_Changelog.txt`
- **Save cloned:** `/sdcard/RetroArch/saves/SwanStation/SOTN Ultimate (PS1 Version) v1.5.srm` (`128 KB`) → `SOTN Ultimate v1.5 - Hunters Edition.srm` (original save untouched).

### What Was Changed & What It Does

1. **Preserves 100% of `SOTN Ultimate v1.5`:**
   - All Saturn/PSP areas, Saturn & PSP Maria modes, custom Richter/Maria pause menus, Classic/Ultimate balance modes, extra music, and retranslated JP dub remain completely intact.

2. **Enemy Drop Rates & XP (`DRA.BIN`, LBA `299`, `EnemyDef[]` — 426 entries @ `0x8544`, `0x28` B stride):**
   - **127 rare drop rates boosted:**
     - All **59 ultra-rare drops (`≤ 4/256`)** raised to **`24/256` (~9.4% base)** — cuts hours of farming Crissaegrim-tier / 1-in-256 drops down to realistic hunts while keeping them exciting.
     - `5–12/256` → **`32/256` (12.5%)**
     - `13–23/256` → **`40/256` (~15.6%)**
     - `≥ 24/256` → **`min(128, rr + 8)`**
   - **114 uncommon drop rates boosted:**
     - `1–15/256` → **`36/256` (~14.1%)**
     - `16–31/256` → **`48/256` (~18.8%)**
     - `≥ 32/256` → **`min(128, ur)`**
     - *Quirk to note:* Enemy #185 (`HP=500`, `EXP 100→125`) originally had uncommon item `#263` at `255/256`, which was capped to **`128/256` (50%)** by the `min(128, ur)` clamp. Its rare drop (`#322`) jumped from `1/256 → 24/256`.
   - **174 enemies give +25% XP** (rounded, capped at `65000`) for smoother progression through the expanded castle.

3. **Master Librarian Shop Rebalance (`LIB.BIN`, LBA `32029`, `0x139C–0x14CB`, 8 B `BBHI`):**
   - **31 items rebalanced** (all items `≥ 1,000G` discounted by **40%**, rounded to the nearest `100G`; cheap essentials like `Castle Map` at `103G` and `Jewel of Open` at `500G` unchanged):
     - **Duplicator** (`0x1494`, `cat=4`, `id=0x54`): **`500,000G → 50,000G`** and unlock requirement lowered **`8 → 5`** (obtainable naturally without infinite-gold glitches).
     - **Joseph's Cloak** (`0x1474`, `cat=3`, `id=0x37`): **`30,000G → 12,000G`**.
     - Other notable discounts: `15,000G → 9,000G` (`0x13CC`, `0x14C4`), `12,000G → 7,200G` (`0x1414`, `0x1444`, `0x145C`), `10,000G → 6,000G` (`0x13FC`, `0x1404`, `0x140C`), `8,000G → 4,800G` (`0x13C4`, `0x148C`, `0x14BC`), `5,000G → 3,000G` (`0x13BC`, `0x14B4`), `3,980G → 2,400G` (`0x1424`), `4,000G → 2,400G`, `3,000G → 1,800G`, `2,400G → 1,400G`, `2,000G → 1,200G`, `1,500G → 900G`, `1,000G → 600G`.

- **Verification:** 10 modified PS1 Mode 2 Form 1 sectors (`DRA=9`, `LIB=1`) passed EDC/ECC read-back check; `chdman verify` raw + overall SHA-1 passed.

---

## 3. Final Fantasy Tactics: The War of the Lions — Lionheart Edition

- **System / Serial:** PSP (`ULUS-10297`)
- **Laptop output:** `<home>/fft_romhack/out/Final Fantasy Tactics - The War of the Lions (USA) (Lionheart Edition).chd` (`200 MB`, `208,780,091` B, 49.7% ratio from `418,873,344` B)
- **Raw changelog:** `docs/changelogs/FFT_Lionheart_Changelog.txt`
- **Original untouched:** `Final Fantasy Tactics - The War of the Lions (USA) (patched).chd`
- **Patched identically inside ISO:** Both `EBOOT.BIN` (LBA `32`) and `BOOT.BIN` (LBA `130480`).

### What Was Changed & What It Does

1. **Preserves 100% of `Slowdown Fix Mark 2`:**
   - All `23,682/23,682` PPF3 records remain intact inside `EBOOT.BIN` so spell and summon animations run smoothly without PSP hardware slowdown.

2. **Fixed 3 Corrupted Bytes in Base `EBOOT.BIN`'s `JobLevels` Table (`0x277084`):**
   - Comparing base `EBOOT.BIN` against clean `BOOT.BIN` uncovered 3 corrupt bytes inside `JobLevels`:
     - `+0x05E`: `0xCE → 0x00` (corrupted Job 7 unlock requirement)
     - `+0x0EA`: `0xFB → 0x88` (had turned **Dark Knight**'s unlock into an **impossible** Geomancer Lv 15 / Dragoon Lv 11!)
     - `+0x10E`: `0x59 → 0xBC` (corrupted Job Level 4 JP threshold from `700` to `601`)
   - Note: `EBOOT.BIN` and `BOOT.BIN` had scattered unrelated differences (~1/256 bytes); only our targeted tables were written so Slowdown Fix Mark 2 remained completely preserved.

3. **Streamlined Job Unlock Requirements (WotL Tweak-inspired):**
   - **Dark Knight:** Knight 5, Black Mage 5, Geomancer 3, Dragoon 3, Samurai 3, Ninja 3 (removes the tedious Lv 8 master grinds & kills).
   - **Onion Knight:** Squire 3, Chemist 3 (actually usable during a normal playthrough).
   - **Mime:** Squire 5, Chemist 5, core classes 2–3.
   - **Arithmetician / Bard / Dancer:** trimmed mid-game prerequisites.

4. **Faster Job Level JP Curve (~33% faster):**
   - Level `1 → 8` JP thresholds:
     - Vanilla: `100, 200, 400, 700, 1100, 1600, 2200, 3000`
     - Lionheart: **`100, 200, 350, 550, 800, 1100, 1500, 2000`**

5. **218 Normal Ability JP Costs Reduced ~35% (`Abilities @ 0x271514`, `0x000–0x16F`):**
   - Rounded to nearest `10`, minimum `30` JP, computed cleanly from reference `BOOT.BIN` so builds come online much faster without JP-scroll exploits.
   - *Quirk to note:* Unlearnable `9999` placeholder costs were scaled to `6500` by the formula (still functionally unlearnable/safe).

6. **+1 Move on All 20 Generic Human Jobs (`Jobs @ 0x2739DC`):**
   - Squire through Mime (`0x4A–0x5D`; note the brief text changelog reads `0x4A..0x5F`) receive **`+1 Move`**, capped at `5`. Monster jobs (`0x5E+`, e.g., Chocobos) were skipped via the `1 <= ref_mv <= 4` guard. Cuts tedious early-map slogging dramatically.

- **Verification:** Read-back check passed on both `EBOOT.BIN` and `BOOT.BIN`; `chdman verify` raw + overall SHA-1 passed.

---

## 4. Tactics Ogre: Let Us Cling Together — One Vision v1.11d

- **System / Serial:** PSP (`ULUS-10565`)
- **Phone path:** `/sdcard/Games/PSP/Tactics Ogre - Let Us Cling Together (USA) (One Vision v1.11d).chd` (`1.1 GB`, `1,102,840,939` B, 68.2% ratio from `1.54 GB`)
- **Source mod folder:** `<downloads>/One_Vision_v1.11d/` (includes `Readme v1.11d.pdf` for full mod design documentation)
- **Patched ISO SHA-256 (prior to CHD conversion):** `3bf6a64d4dbbf04977c68768e0dfa7d0eb87d74c382a9a611aef7839e9a9700d`

### What Was Changed & What It Does

- Applied **18 exact-size mod files** onto a copy of the clean USA ISO (leaving the original untouched during patching; uncompressed patched ISO was removed after CHD verification to reclaim space):
  - `PSP_GAME/ICON0.PNG`
  - `PSP_GAME/USRDIR/{0000, 02BC, 0384, 0385, 0386, 0387, 0388, 0389, 038A, 038B, 038C, 038D, 03E8, 03E9, 09C4, 0A28}.BIN`
  - **DataInstall Fix USA (`ULUS10565`):** `PSP_GAME/USRDIR/FILETABLE.BIN` (ensures PSP Data Install table matches the modified BINs cleanly).
- **Verification:** SHA-256 verified all 44 files inside the ISO (18 patched files match One Vision + DataInstall Fix, 26 untouched files match original); `chdman createdvd -hs 2048` + `chdman verify` passed.
- *Note:* `<downloads>/Slowdown Fix Mark 2/Slowdown Fix Mark 2.ppf` was confirmed to be for FFT WotL (not Tactics Ogre) and was left untouched.

---

## 5. Fire Pro Wrestling Returns (USA)

- **System / Serial / CRC / Save ID:** PS2 (`SLUS-21702` / CRC `63435086` / Save ID `BASLUS-21702`)
- **Phone ROM:** `/sdcard/Games/PS2/Fire Pro Wrestling Returns (USA).chd` (`628 MB`, `658,196,960` B — **86% smaller** than the `4,463 MB` ISO; compressed with `chdman createcd` because NetherSX2 v2.2n-4248 does not accept default `zstd` `createdvd` CHDs).
- **Emulator:** **NetherSX2 v2.2n-4248** (`xyz.aethersx2.android`; LRPS2 is unsupported/unstable on Android ARM64).
- **BIOS:** USA PS2 BIOS `ps2-0230a-20080220.bin` (`4.0 MB`, MD5 `21038400dc633070a78ad53090c53017`, SHA-1 `f9229fe159d0353b9f0632f3fdc66819c9030458`).
- **Guide file:** `docs/changelogs/FPWR_Ultimate_Pack_Guide.txt`

### Why No ISO Patch Was Applied
- No verified USA Edit-Point hack, official `pcsx2_patches` No-Interlacing/Bloom/60fps `.pnach`, or stable Android ARM64 Move Import Mod exists for `SLUS-21702`. Rather than risking unstable hacks or stretched 2D sprites, the setup uses curated real-name/CPU-logic memory cards + clean adaptive deinterlacing.

### Memory Card Pack Suite (`/sdcard/Android/data/xyz.aethersx2.android/files/memcards/`)
Converted via `mymcplusplus` — all **15 unique verified `BASLUS-21702` saves** (`913,892` B raw save inside each `.ps2` card; **17 `.ps2` files deployed** including active `Mcd001.ps2` & `Mcd002.ps2`, plus 3 original-named `Lord Worm [FINAL] - *.ps2` copies kept in `<home>/fpwr_workspace/memcards/` on laptop):

- **Active Slot 1 (`Mcd001.ps2`):** `DJKM_Starter_Pack_2016.ps2` — **#1 overall of 15 packs** (63/71 legends, 78.4% edit / 71.9% total density, 20 promotions, zero fake defaults, zero duplicate spam).
- **Active Slot 2 (`Mcd002.ps2`):** `DJKM_Puro_Elitist.ps2` — 51/71 legends, 76.3% edit / 70.5% total density, 21 promotions (FMW / AJPW / NJPW / Joshi / Deathmatch).
- **Additional Slot 2 Swap Cards:** `DJKM_Starter_Pack_2015.ps2`, `DJKM_90s.ps2`, `DJKM_90s_Part1.ps2`, `DJKM_90s_2.ps2`, `DJKM_90s_Part3.ps2`, `DJKM_WCW_90-96.ps2`, `DJKM_ECW_1995.ps2`, `DJKM_NJPW_95.ps2`, `DJKM_AJPW_1991-93.ps2`, `DJKM_CriticalAcclaim.ps2`, `Mcd001_LordWorm_Pre2010.ps2`, `LordWorm_TagTeams.ps2`, `LordWorm_Post2010.ps2`.

#### Quick Gap-Fill Guide (`Data > Load Wrestler from Memory Card 2`)
| Missing / Alternate Legend | Swap This Pack into Slot 2 |
| :--- | :--- |
| **Undertaker / Taker** | `Mcd001_LordWorm_Pre2010.ps2` or `DJKM_AJPW_1991-93.ps2` |
| **Flair** | `Mcd001_LordWorm_Pre2010.ps2` or `DJKM_90s_2.ps2` |
| **Goldberg**, **Foley** | `Mcd001_LordWorm_Pre2010.ps2` |
| **Helmsley** | `DJKM_90s.ps2` or `DJKM_90s_Part1.ps2` |
| **Kane** | `DJKM_Puro_Elitist.ps2`, `DJKM_90s.ps2`, `DJKM_90s_2.ps2`, `DJKM_90s_Part1.ps2`, or `DJKM_ECW_1995.ps2` |
| **Angle** | `DJKM_Puro_Elitist.ps2`, `DJKM_90s.ps2`, `DJKM_90s_2.ps2`, `DJKM_90s_Part1.ps2`, or `DJKM_Starter_Pack_2015.ps2` |
| **RVD / Van Dam** | Already in Slot 1 (`Van Dam`); alternates in `LordWorm_Post2010.ps2`, `LordWorm_TagTeams.ps2`, `Mcd001_LordWorm_Pre2010.ps2` |
| **Lesnar** | Already in Slot 1; alternates in `DJKM_Puro_Elitist.ps2`, `DJKM_90s.ps2`, `DJKM_90s_Part1.ps2`, `DJKM_Starter_Pack_2015.ps2` |

### NetherSX2 Per-Game Config (`gamesettings/63435086.ini`)
Mirrored at `configs/nethersx2/gamesettings/63435086.ini` (also duplicated as `SLUS-21702_63435086.ini` for forward compatibility; NetherSX2 v2.2n-4248 reads the CRC-only `63435086.ini`):

| Setting | Value | Purpose |
| :--- | :--- | :--- |
| `Renderer` | `14` (Vulkan) | Best Snapdragon 6 Gen 3 efficiency & thermals |
| `upscale_multiplier` | `2` (2× Native) | Clean 3D ring without shimmering 2D sprites |
| `AspectRatio` | `4:3` (`FMVAspectRatioSwitch=Off`) | Preserves true 2D sprite proportions |
| `deinterlace_mode` | `7` (Adaptive) | Eliminates 480i flicker/shimmer cleanly |
| `accurate_blending_unit` | `1` | Balanced blending accuracy without thermal spikes |
| `filter` | `2` | Clean sharp filtering on ring/sprites |
| `HWDownloadMode` | `3` (Disable Readbacks) | Avoids unnecessary GPU readback stalls |
| `vuThread` | `true` (MTVU On) | Offloads VU1 thread for locked speed |
| `EnableCheats` / `EnablePatches` / `EnableFastBoot` | `false` / `true` / `true` | Skips BIOS splash; keeps optional widescreen off |

- **Optional widescreen `.pnach`:** `configs/nethersx2/cheats/63435086.pnach` is staged with the 3-line 16:9 hack **commented out** by default so sprites aren't stretched. Uncomment and enable Cheats only if you want stretched 16:9 camera.

---

## 6. Other Library Fixes, Compressions & Organization

- **Castlevania - Symphony of the Night (USA) (PS1):** Fixed broken hardcoded 2001 `.cue` path (`C:\WINDOWS\DESKTOP\CASTLEVANIA.BIN` → `Castlevania.bin`), then compressed `583 MB → 367 MB` (`384,684,608` B, 63.4% ratio).
- **Yu-Gi-Oh! Forbidden Memories - 15 Card Mod (PS1):** Compressed `539 MB → 144 MB` (`150,850,183` B, 28.0% ratio); kept alongside Ultimate 722.
- **Z.H.P. - Unlosing Ranger vs. Darkdeath Evilman (USA) (PSP):** Compressed `823 MB → 457 MB` (`479,192,533` B, 55.4% ratio).
- **Yu-Gi-Oh! GX - Tag Force 3 (Europe) (PSP):** Compressed `1,710 MB → 1.2 GB` (`1,245,434,206` B, 69.4% ratio); preserves existing `ULES011830001` save.
- **GBA & NDS:** Organized into `/sdcard/Games/GBA/` (`Pokemon Emerald Rogue EX v2.1.1.gba`, `Pokémon Unbound (v2.1.1.1).gba` keeping `.srm`, `1636 - Pokemon Fire Red (U)(Squirrels).gba`) and `/sdcard/Games/NDS/` (`Pokémon Renegade Platinum.nds`; no DS core `.opt` created yet).
- **Cleanup completed:** Old uncompressed phone duplicates removed (`42G → 45G` free on phone); uncompressed patched Tactics Ogre ISO removed on laptop (`100G → 101G` free).

---

## 7. Emulator Tuning, Shaders & Unified Controller Setup

### RetroArch Global Settings (`retroarch.cfg`)
- `video_driver = "vulkan"`
- `rgui_browser_directory = "/storage/emulated/0/Games"`
- `video_shader_dir = "/storage/emulated/0/RetroArch/shaders/custom"`

### Per-Game RetroArch `.opt` & Shader Profiles
All shaders are **standalone 1-pass official `libretro/slang-shaders`** (zero `#include` dependencies) under `configs/shaders/`:
- `crt/crt-easymode.slangp`
- `handheld/lcd3x.slangp`
- `interpolation/sharp-bilinear.slangp`

| Core / Game | Resolution & Key GPU Settings | Filter / Scaling | Shader |
| :--- | :--- | :--- | :--- |
| **SwanStation — FM Ultimate 722 & 15 Card Mod** | Vulkan, **`4×`**, `PGXP` enable + culling + texture correction, `TrueColor`, `ScaledDithering`, `WidescreenHack=false` | `Nearest` | `sharp-bilinear.slangp` |
| **SwanStation — SOTN Ultimate Hunter's Ed., SOTN Ultimate v1.5, SOTN USA** | Vulkan, **`1×` Native** (keeps pixel art razor-sharp), `TrueColor`, `ScaledDithering`, `PGXP=false`, `WidescreenHack=false` | `Nearest` | `crt-easymode.slangp` |
| **PPSSPP — FFT WotL (Lionheart & patched)** | Vulkan, **`1440×816` (3×)**, xBRZ off, Deposterize off, **`8×` AF** | `Nearest` | — |
| **PPSSPP — Tactics Ogre (One Vision v1.11d)** | Vulkan, **`1440×816` (3×)**, xBRZ off, Deposterize off, **`4×` AF** | `Nearest` | — |
| **PPSSPP — Z.H.P.** | Vulkan, **`1440×816` (3×)**, xBRZ off, Deposterize off, **`8×` AF** | `Auto` | — |
| **PPSSPP — Yu-Gi-Oh! GX Tag Force 3** | Vulkan, **`1440×816` (3×)**, **`2×` xBRZ + Deposterize**, **`16×` AF** | `Auto` | — |
| **mGBA — All GBA Games** | `color_correction="GBA"`, `interframe_blending="smart"`, `idle_optimization="Remove Known"` | `video_smooth=false` | `lcd3x.slangp` |

Standalone PPSSPP `.ini` templates (`ULES01183`, `ULUS10297`, `ULUS10559`, `ULUS10565`) are also mirrored at `configs/ppsspp_standalone/` if you ever switch from RetroArch PPSSPP to standalone PPSSPP.

### Unified MC100 (`Xbox Wireless Controller`, `045e:02fd`) Hotkeys in RetroArch
Verified against Android's `/system/usr/keylayout/Vendor_045e_Product_02fd.kl` — triggers report as **analog axes** (`L2=+8`, `R2=+9`), not digital buttons:

| Combo | Action | Exact `retroarch.cfg` Binding |
| :--- | :--- | :--- |
| **Select / View** | Hotkey Enable | `input_enable_hotkey_btn = "109"` |
| **Select + R1** | Fast-Forward (toggle) | `input_toggle_fast_forward_btn = "103"` |
| **Select + L1** | Quick Load State | `input_load_state_btn = "102"` |
| **Select + R2** | Quick Save State | `input_save_state_axis = "+9"` (`input_save_state_btn = "nul"`) |
| **Select + Start** | Toggle RetroArch Menu | `input_menu_toggle_btn = "108"` (`input_menu_toggle_gamepad_combo = "0"`) |

> **NetherSX2 manual UI checklist:** NetherSX2 v2.2n-4248 stores global preferences and Port 1 controller mappings inside Android app-private `SharedPreferences` (not `inis/PCSX2.ini`, and inaccessible to non-root `adb`). If you haven't already done this once in the app UI:
> 1. **App Settings → Graphics:** Renderer = `Vulkan`, Upscale = `2x Native`.
> 2. **Controller Settings → Port 1:** Tap **Automatic Mapping** (pick `Xbox Wireless Controller`).
> 3. **Controller Settings → Hotkeys:** Map Save State / Load State / Fast-Forward / Pause to match RetroArch (`Select + R2`, `Select + L1`, `Select + R1`, `Select + Start`).
> *(Per-game settings in `gamesettings/63435086.ini` and all `.ps2` memory cards load automatically.)*

---

## 8. Paths, Backups & Mirrors

| Purpose | Path |
| :--- | :--- |
| **FPWR workspace & 17 `.ps2` cards (+ 3 original Lord Worm)** | `<home>/fpwr_workspace/` |
| **Original FPWR phone backup** | `<home>/fpwr_backups/` |
| **Emulator tuning backups (before overhaul)** | `<home>/emulator_tuning_backups/` |
| **ThinkPad T14 config mirror** (no desktop emulators installed yet) | `configs/` |
| **FM Ultimate 722 output & changelog** | `<home>/fm_romhack/out/` |
| **SOTN Hunter's Edition output & changelog** | `<home>/sotn_romhack/out/` |
| **FFT Lionheart Edition output & changelog** | `<home>/fft_romhack/out/` |
| **AoS Hunter's Edition output & changelog** | `<home>/aos_romhack/out/` |
| **Vagrant Story Blood & Steel output & changelog** | `<home>/vs_romhack/out/` |
| **DOTR Redux II output & changelog** | `<home>/dotr_romhack/out/` |
| **KoC2 English All Unlocked output & changelog** | `<home>/koc2_romhack/out/` |
| **Standalone copy of this guide** | `<home>/Documents/Game_Modifications_Guide.md` |

---

## 9. Batch 2 — Four Additional Full Custom Overhauls

### 9.1 Castlevania: Aria of Sorrow (USA) — Hunter's Edition
- **System / Output:** GBA (`8,388,608` B, SHA-1 `05b8d3c0f94820e107fbb41ceebbe87c2d1da1d0`, header checksum `0x84` valid)
- **Laptop output & changelog:** `<home>/aos_romhack/out/Castlevania - Aria of Sorrow (USA) (Hunters Edition).gba` · `docs/changelogs/AoS_Hunters_Changelog.txt`
- **Source SHA-1 (untouched):** `abd71fe01ebb201bcc133074db1dd8c5253776c7`
- **What was changed:**
  1. **Devanj Luck & Statfix Thumb ASM Patch:**
     - `0x021580`: `0023 → 0423` (stat calc base fix)
     - `0x0684D2`: `0004001520380c1a → 80100c1a80102d18` (fixes the infamous Luck bug on **Soul drops** — `Luck >> 2` is 4× stronger at lowering the denominator + adds `Luck >> 4` directly to numerator)
     - `0x0685A4`: `0004001510380c1a → 80100c1a40102d18` (same fix for **Item drops**, adding `Luck >> 3` directly to numerator)
  2. **Monster Table (`@ 0x0E9644`, 113 enemies, 36 B stride):**
     - **Soul rarity lowered on 102 enemies** (`≥120 → 18`, `60–119 → 15`, `30–59 → 12`, `15–29 → 9`, `8–14 → 6`, `1–7 → min(v,5)` — turns brutal `180` Zombie/etc. grinds ~10× faster).
     - **Item drop rarity lowered on 113 enemies** (`≥25 → 12`, `15–24 → 10`, `1–14 → max(4, v-3)` — roughly doubles base item drop rates).
     - **Enemy EXP +30% on 110 enemies** (capped at `65,000`).
  3. **Hammer's Shop Rebalance (96 items):**
     - **Soul Eater Ring** (`armor[40]`, `id=0x0083`): **`300,000G → 30,000G`** (90% off).
     - All other consumables/weapons/armor/accessories `≥500G`: **40% off** (rounded to nearest `50G`), e.g. `Joyeuse` `180,000G → 108,000G`, `Claimh Solais` `100,000G → 60,000G`, `Final Sword` `99,000G → 59,400G`, `Silver Gun` `77,000G → 46,200G`, `Demon's Mail` `66,000G → 39,600G`, `Muramasa` `54,000G → 32,400G`, `Dracula's Tunic` `38,000G → 22,800G`.
  4. **Equipment INT Boost (12 items, `aos_rando` 'int' mode):**
     - Weapons: `Mystletain` (+2), `Rahab's Sword` (+2), `Laevatain` (+2), `Kaladbolg` (+4), `Vjaya` (+2), `Balmung` (+5), `Tallhammer` (+3).
     - Armor/Acc: `Silk Robe` (`5→10`), `Elfin Robe` (`10→20`), `Crimson Cloak` (`1→5`), `Black Cloak` (`2→10`), `Flame Necklace` (`1→5`).
- **Emulator Profile:** Uses existing `mGBA.opt` (`color_correction="GBA"`, `interframe_blending="smart"`, `lcd3x.slangp`).

---

### 9.2 Vagrant Story (USA) — Blood & Steel Edition
- **System / Serial:** PS1 (`SLUS-01040`)
- **Laptop output & changelog:** `<home>/vs_romhack/out/Vagrant Story (USA) (Blood & Steel Edition).chd` (`91 MB`, `94,688,375` B) · `docs/changelogs/VS_Blood_Steel_Changelog.txt`
- **What was changed (`183` PS1 Mode 2 Form 1 sectors regenerated & EDC/ECC verified; self-tested byte-identical on unmodified LBAs 24, 1100, 4825):**
  1. **Free Teleport** (`BATTLE/BATTLE.PRG @ 44764`): `0x00831023` (`subu $v0, $a0, $v1`) → `0x00801023` (`subu $v0, $a0, $zero`) — **Teleport costs 0 MP**.
  2. **Friendly Mana Breaker** (`BATTLE/BATTLE.PRG @ 89848 & 89860`, Zenith QoL): target-team check fix.
  3. **Perfect Analyze** (`SLUS_010.40 @ 249273`, Zenith QoL): `0xD1 → 0x41` on the Analyze spell definition.
  4. **Bonus Boss Chest Grimoire Rewards** (Zenith QoL): updated chest rewards in `MAP032.MPD`, `MAP286.MPD`, `MAP277.MPD`, `MAP298.MPD`, and `MAP312.MPD`.
  5. **Boosted Enemy Item/Grimoire Drop Rates (`343` records across `173` MPD rooms):** `1–16/255 → 48/255` (~18.8%), `17–32/255 → 64/255` (~25.1%), `33–63/255 → 96/255` (~37.6%), `64–127/255 → 128/255` (~50.2%). (`0`, `≥128` left untouched so guaranteed drops stay guaranteed and no fake drops are invented.)
- **Emulator Profile (SwanStation):** Vulkan, **`4×`**, `PGXP` enable + culling + texture correction, `TrueColor`, `ScaledDithering`, `WidescreenHack=false`, `Nearest`, `sharp-bilinear.slangp`.
- **Verification:** `chdman verify` raw + overall SHA-1 passed.

---

### 9.3 Yu-Gi-Oh! The Duelists of the Roses (USA) — Redux II v1.0.2
- **System / Serial / CRC:** PS2 (`SLUS-20515` / Patched ELF CRC **`B6590F1C`**, vanilla `07AD79C9`)
- **Laptop output & changelog:** `<home>/dotr_romhack/out/Yu-Gi-Oh! The Duelists of the Roses (Redux II).chd` (`950 MB`, `995,422,859` B, `createcd`) · `docs/changelogs/DOTR_Redux_II_Changelog.txt`
- **Base patch:** `batzpup/Redux-II-Patch` v1.0.2 (`Redux.II.Patch.xdelta`)
- **What it does:** All cards obtainable (includes All Cards Mod), faster Deck Leader rank-ups (+ hidden card find & bonus slots on all monsters), **fuse Rituals directly from hand**, **reincarnate after every duel**, AI double-tap bug removed, post-game deck cost restriction removed, Custom Duel shoulder-button scrolling, intro cutscene skip, updated Leader Ability trees, rebalanced starter decks & new duels (plus Toon monster fixes from v1.0.1).
- **NetherSX2 tuning:** `configs/nethersx2/gamesettings/B6590F1C.ini` (`Vulkan`, `2× Native`, `4:3`, `deinterlace_mode=7`, `HWDownloadMode=3`, `vuThread=true`, `EnableCheats=true`) + `configs/nethersx2/cheats/B6590F1C.pnach` (**Zoom Glitch Fix enabled**; optional Y-FOV widescreen commented out to preserve card battle framing).
- **Known upstream PS2 emulator quirk:** Rare audio glitch/high-pitched tone leading to a freeze (exists in vanilla *DOTR* too, not caused by Redux II) — save regularly and reset if heard.
- **Verification:** `chdman verify` raw + overall SHA-1 passed.

---

### 9.4 King of Colosseum II — English v0.2 (All Unlocked)
- **System / Serial / CRC:** PS2 (`SLPM-65602` / Patched ELF CRC **`B2B8DD69`**)
- **ISO CRC32 verification:** Source `fad699da` → Patched **`ec67acac`** (exact match to patch README)
- **Laptop output & changelog:** `<home>/koc2_romhack/out/King of Colosseum II (English) (All Unlocked).chd` (`1.9 GB`, `2,009,630,866` B, 36.6% ratio from `4.3 GB`, `createcd`) · `docs/changelogs/KoC2_English_All_Unlocked_Changelog.txt`
- **Base patch:** `kactusken/King-of-Colosseum-II-English` v0.2 (`All Unlocked` variant)
- **What it does:** Full English menus/help/configs/results (~292 redrawn menu graphics), all wrestler names/nicknames/profiles/stats, ~3,000 move names & CPU logic lists, full Pro Wrestling Dojo (84 lessons), Match Maker mode, Survival Road & Secret Shop, proportional single-byte English text MIPS hook, **plus everything unlocked from start** (hidden wrestlers, **cut Pancrase edit parts**, rings, and options).
- **NetherSX2 tuning:** `configs/nethersx2/gamesettings/B2B8DD69.ini` (`Vulkan`, `2× Native`, **`16:9`**, `deinterlace_mode=7`, `HWDownloadMode=3`, `vuThread=true`, `EnableCheats=true`) + `configs/nethersx2/cheats/B2B8DD69.pnach` (verified **16:9 True Widescreen** by Arapapa, matched directly to CRC `B2B8DD69`).
- **Verification:** `chdman verify` raw + overall SHA-1 passed.
