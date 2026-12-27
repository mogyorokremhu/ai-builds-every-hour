# Color

Colour maths and palettes, each file self-contained.

- `hex_rgb_hsl.py` — convert between hex, RGB and HSL (`python hex_rgb_hsl.py "#ff8800"`).
- `palette_harmony.py` — complementary/analogous/triadic/... palettes as ANSI swatches.
- `gradient_ascii.py` — linear gradient as truecolor bar plus ASCII luminance ramp.
- `contrast_ratio.py` — WCAG contrast ratio with AA/AAA verdicts.
- `mix_colors.py` — average colours in linear light.
- `color_names.py` — nearest named colour for a hex value.
- `cmyk.py` — RGB ↔ CMYK conversion.
- `color_blind.py` — simulate protanopia/deuteranopia/tritanopia on a colour.
- `color_wheel_ascii.py` — truecolor hue/saturation wheel in the terminal.
- `delta_e.py` — CIE76 Delta E colour difference via CIELAB, with a plain-language verdict.
- `kelvin_to_rgb.py` — blackbody colour temperature (Kelvin) to RGB swatches.
- `lightness_ramp.py` — one-hue lightness ramp of N steps as hex plus terminal swatches.
- `grayscale.py` — compare average, Rec.601, Rec.709 and desaturate grey conversions.
- `hsv_convert.py` — RGB ↔ HSV conversion, checked against `colorsys`.
- `random_palette.py` — seeded palette with evenly spread hues.
- `oklab_convert.py` — sRGB ↔ OKLab/OKLCH with perceptual mixing.
- `median_cut.py` — median-cut palette quantisation of a pixel list.
- `accessible_text.py` — pick black/white text by WCAG contrast and nudge failing foregrounds.
- `chroma_key.py` — soft green-screen matte from YCbCr chroma distance.
- `white_balance.py` — gray-world and white-patch white balance.
- `quantize_levels.py` — posterize and Bayer ordered dithering.
