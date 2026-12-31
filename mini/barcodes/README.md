# barcodes
Barcode and product-code helpers (standard library only, each runnable).
- `ean13_check.py` — EAN-13 / UPC-A / EAN-8 check digits and validation.
- `code39.py` — Code 39 encoder with an ASCII bar rendering.
- `isbn.py` — ISBN-10/13 validation and ISBN-10 → ISBN-13 conversion.
- `itf.py` — Interleaved 2 of 5 encoder/decoder with ASCII rendering.
- `codabar.py` — Codabar encoder with start/stop handling and ASCII bars.
- `upce.py` — UPC-A ↔ UPC-E zero-suppression compress/expand.
- `code128_checksum.py` — Code 128 set B symbol values and mod-103 checksum.
- `msi_plessey.py` — MSI Plessey Mod 10 / Mod 11 check digits.
- `gtin_convert.py` — GTIN-8/12/13/14 validation and padding to GTIN-14.
- `upca_checkdigit_fix.py` — lists single-digit corrections for a UPC-A code that fails its check.
- `bar_width_module.py` — converts scanned bar/space pixel widths to module counts.
- `quiet_zone.py` — checks left/right quiet-zone margins against per-symbology minimums.
