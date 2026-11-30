"""Convert text into Unicode styles: fullwidth, small caps, upside-down, bubble, mirrored."""
import sys

SMALL = dict(zip("abcdefghijklmnopqrstuvwxyz", "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀsᴛᴜᴠᴡxʏᴢ"))
FLIP = dict(zip("abcdefghijklmnopqrstuvwxyz.,!?'()_", "ɐqɔpǝɟƃɥᴉɾʞlɯuodbɹsʇnʌʍxʎz˙'¡¿,)(‾"))


def fullwidth(s: str) -> str:
    return "".join(chr(ord(c) + 0xFEE0) if "!" <= c <= "~" else ("　" if c == " " else c) for c in s)


def small_caps(s: str) -> str:
    return "".join(SMALL.get(c, c) for c in s.lower())


def upside_down(s: str) -> str:
    return "".join(FLIP.get(c, c) for c in reversed(s.lower()))


def bubble(s: str) -> str:
    out = []
    for c in s:
        if "A" <= c <= "Z":
            out.append(chr(0x24B6 + ord(c) - 65))
        elif "a" <= c <= "z":
            out.append(chr(0x24D0 + ord(c) - 97))
        elif c == "0":
            out.append("⓪")
        elif "1" <= c <= "9":
            out.append(chr(0x2460 + ord(c) - 49))
        else:
            out.append(c)
    return "".join(out)


STYLES = {"fullwidth": fullwidth, "smallcaps": small_caps, "upsidedown": upside_down, "bubble": bubble}

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "Hello, World 2026!"
    for name, fn in STYLES.items():
        print(f"{name:>10}: {fn(text)}")
