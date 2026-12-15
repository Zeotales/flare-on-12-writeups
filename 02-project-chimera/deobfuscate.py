"""
Flare-On 12 - Stage 02: Project Chimera
Static bytecode inspection helper and XOR + ARC4 deobfuscation solver.
"""

import dis
import marshal
import zlib


def inspect_marshaled_layer(compressed_blob: bytes) -> None:
    """Safely decompresses and disassembles a marshaled Python code object without executing it."""
    raw_code = zlib.decompress(compressed_blob)
    code_obj = marshal.loads(raw_code)
    print(f"[+] Disassembling code object: {code_obj.co_name} ({code_obj.co_filename})")
    dis.dis(code_obj)


def recover_authorized_user(expected_signature: bytes, xor_offset: int = 42) -> str:
    """Reverses the single-pass incremental XOR check: enc[i] = orig[i] ^ (i + 42)."""
    recovered = bytes(
        byte ^ ((idx + xor_offset) & 0xFF)
        for idx, byte in enumerate(expected_signature)
    )
    return recovered.decode("utf-8")


def arc4_decrypt(key: bytes, ciphertext: bytes) -> bytes:
    """Pure-Python ARC4 (RC4) implementation requiring no third-party dependencies."""
    s_box = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s_box[i] + key[i % len(key)]) % 256
        s_box[i], s_box[j] = s_box[j], s_box[i]

    i = j = 0
    plaintext = bytearray()
    for byte in ciphertext:
        i = (i + 1) % 256
        j = (j + s_box[i]) % 256
        s_box[i], s_box[j] = s_box[j], s_box[i]
        k = s_box[(s_box[i] + s_box[j]) % 256]
        plaintext.append(byte ^ k)
    return bytes(plaintext)


def main() -> None:
    expected_signature = bytes([
        0x6D, 0x1B, 0x40, 0x49, 0x1D, 0x41, 0x70, 0x75,
        0x40, 0x06, 0x53, 0x06, 0x58, 0x68, 0x6A, 0x06,
        0x49, 0x08, 0x08, 0x4F, 0x5D, 0x5B, 0x7B
    ])
    authorized_user = recover_authorized_user(expected_signature)
    print(f"[+] Recovered Authorized Username: {authorized_user}")
    print("[+] Ready to decrypt ENCRYPTED_CHIMERA_FORMULA via ARC4 using recovered key.")


if __name__ == "__main__":
    main()