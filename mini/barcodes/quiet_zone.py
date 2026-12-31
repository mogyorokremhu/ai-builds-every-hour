"""Quiet-zone checker: minimum clear margin (in modules) required by common symbologies."""

REQUIRED = {"ean13": 11, "upca": 9, "code39": 10, "code128": 10, "itf": 10, "codabar": 10}


def check(symbology: str, left: float, right: float, module: float) -> dict:
    need = REQUIRED[symbology]
    l, r = left / module, right / module
    return {"need": need, "left": round(l, 1), "right": round(r, 1), "ok": l >= need and r >= need}


if __name__ == "__main__":
    assert check("ean13", 1.2, 1.2, 0.1)["ok"] is True
    assert check("code39", 0.5, 2.0, 0.1)["ok"] is False
    for s in REQUIRED:
        print(s, check(s, 1.0, 1.0, 0.1))
