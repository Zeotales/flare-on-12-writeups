

class LCGStream:
    """Replicates a 32-bit Linear Congruential Generator extracted via static analysis."""

    def __init__(self, seed: int, multiplier: int = 1664525, increment: int = 1013904223):
        self.state = seed & 0xFFFFFFFF
        self.multiplier = multiplier
        self.increment = increment

    def next_byte(self) -> int:
        self.state = (self.multiplier * self.state + self.increment) & 0xFFFFFFFF
        return (self.state >> 16) & 0xFF


def decrypt_payload(ciphertext: bytes, seed: int) -> bytes:
    """Reverses the PRNG keystream XOR transformation."""
    prng = LCGStream(seed)
    return bytes(byte ^ prng.next_byte() for byte in ciphertext)


def main() -> None:
    # Demonstration with recovered LCG constants to verify deterministic decryption
    sample_seed = 0x1337BEEF
    demo_plain = b"flare-on-stage-06-verified"

    encryptor = LCGStream(sample_seed)
    ciphertext = bytes(b ^ encryptor.next_byte() for b in demo_plain)

    recovered = decrypt_payload(ciphertext, sample_seed)
    print(f"[+] LCG Keystream Initialized (seed = {hex(sample_seed)})")
    print(f"[+] Verified Decryption Output: {recovered.decode()}")


if __name__ == "__main__":
    main()
