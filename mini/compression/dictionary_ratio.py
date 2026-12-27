"""Compare compression ratios of zlib levels, bz2 and lzma on a few synthetic inputs."""
import bz2
import lzma
import random
import zlib


def samples() -> dict[str, bytes]:
    rnd = random.Random(1)
    words = ["alpha", "beta", "gamma", "delta", "omega", "sigma"]
    return {
        "repeated": b"abcabcabc" * 500,
        "text-ish": " ".join(rnd.choice(words) for _ in range(1500)).encode(),
        "random": bytes(rnd.randrange(256) for _ in range(4000)),
    }


def main() -> None:
    codecs = {
        "zlib-1": lambda d: zlib.compress(d, 1),
        "zlib-9": lambda d: zlib.compress(d, 9),
        "bz2": bz2.compress,
        "lzma": lzma.compress,
    }
    for name, data in samples().items():
        row = "  ".join(f"{c}:{len(f(data)) / len(data):6.3f}" for c, f in codecs.items())
        print(f"{name:9} {len(data):5}B  {row}")


if __name__ == "__main__":
    main()
