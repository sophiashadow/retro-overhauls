# Shaders

These `.cfg` profiles reference 3 lightweight, standalone 1-pass shaders from the official [`libretro/slang-shaders`](https://github.com/libretro/slang-shaders) repository (not bundled here to respect upstream licensing):

| Profile | Upstream Preset | Used For |
| :--- | :--- | :--- |
| CRT (sharp, OLED-friendly) | `crt/crt-easymode.slangp` | `Castlevania: SOTN` (`1×` Native) |
| Handheld LCD Grid | `handheld/lcd3x.slangp` | `mGBA` (all GBA titles incl. `Aria of Sorrow`) |
| Sharp Interpolation | `interpolation/sharp-bilinear.slangp` | `4×` PGXP PS1 (`Forbidden Memories`, `Vagrant Story`) |

Download the matching `.slangp` and `.slang` files from [`libretro/slang-shaders`](https://github.com/libretro/slang-shaders) and place them under:

```text
<RetroArch>/shaders/custom/
├── crt/crt-easymode.slangp (+ shaders/crt-easymode.slang)
├── handheld/lcd3x.slangp (+ shaders/lcd3x.slang)
└── interpolation/sharp-bilinear.slangp (+ shaders/sharp-bilinear.slang)
```
