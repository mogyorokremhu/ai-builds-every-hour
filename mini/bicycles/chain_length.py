"""Chain length in links from chainring/cog teeth and chainstay length."""
import math

def chain_links(front, rear, stay_in):
    """Standard formula (1/2 inch pitch): links = 2*C + (F+R)/2 + correction."""
    c = stay_in / 0.5  # chainstay in links of pitch
    links = 2 * c + (front + rear) / 2 + ((front - rear) / (2 * math.pi)) ** 2 / c
    n = math.ceil(links)
    return n + (n % 2)  # chains need an even link count

if __name__ == "__main__":
    for f, r in [(50, 28), (42, 34), (30, 11)]:
        print(f"{f}x{r}, 16.5in stay -> {chain_links(f, r, 16.5)} links")
