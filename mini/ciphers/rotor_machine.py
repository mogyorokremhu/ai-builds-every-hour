"""Tiny three-rotor machine (Enigma-style, no plugboard): reciprocal, so the same command decrypts.
Usage: python rotor_machine.py START "text"   (START = three letters, e.g. AAA)"""
import sys

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ROTORS = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ", "AJDKSIRUXBLHWTMCQGZNPYFVOE", "BDFHJLCPRTXVZNYEIWGAKMUSQO"]
NOTCH = "QEV"
REFLECTOR = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


def _step(pos: list[int]) -> None:
    if pos[1] == A.index(NOTCH[1]):
        pos[0] = (pos[0] + 1) % 26
        pos[1] = (pos[1] + 1) % 26
    elif pos[2] == A.index(NOTCH[2]):
        pos[1] = (pos[1] + 1) % 26
    pos[2] = (pos[2] + 1) % 26


def _pass(c: int, rotor: str, shift: int, inverse: bool = False) -> int:
    c = (c + shift) % 26
    c = rotor.index(A[c]) if inverse else A.index(rotor[c])
    return (c - shift) % 26


def crypt(text: str, start: str = "AAA") -> str:
    pos = [A.index(ch) for ch in start.upper()]
    out = []
    for ch in text.upper():
        if ch not in A:
            out.append(ch)
            continue
        _step(pos)
        c = A.index(ch)
        for r in (2, 1, 0):
            c = _pass(c, ROTORS[r], pos[r])
        c = A.index(REFLECTOR[c])
        for r in (0, 1, 2):
            c = _pass(c, ROTORS[r], pos[r], inverse=True)
        out.append(A[c])
    return "".join(out)


if __name__ == "__main__":
    print(crypt(sys.argv[2], sys.argv[1]) if len(sys.argv) > 2 else crypt("HELLO WORLD"))
