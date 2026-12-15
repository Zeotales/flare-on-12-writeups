

import struct
import sys
from pathlib import Path


def verify_pe_header(data: bytearray) -> int:
    """Validates DOS ('MZ') and PE ('PE\\0\\0') signatures and returns the PE header offset."""
    if data[:2] != b"MZ":
        raise ValueError("Invalid DOS header: missing 'MZ' magic bytes.")

    pe_offset = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe_offset : pe_offset + 4] != b"PE\x00\x00":
        raise ValueError("Invalid PE signature at e_lfanew offset.")

    return pe_offset


def apply_patches(data: bytearray, patches: dict[int, bytes]) -> bytearray:
    """Applies byte-level patches at known file offsets on an in-memory buffer."""
    patched = bytearray(data)
    for offset, replacement in patches.items():
        end = offset + len(replacement)
        if end > len(patched):
            raise IndexError(f"Patch offset {hex(offset)} exceeds file size.")
        patched[offset:end] = replacement
        print(f"[+] Patched {len(replacement)} byte(s) at offset {hex(offset)}")
    return patched


def rolling_xor_decode(encoded: bytes, key: bytes) -> bytes:
    """Decodes a byte buffer using a repeating multi-byte XOR key."""
    return bytes(b ^ key[idx % len(key)] for idx, b in enumerate(encoded))


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python patch_and_decode.py <path_to_UnholyDragon.exe>")
        sys.exit(1)

    target = Path(sys.argv[1])
    if not target.is_file():
        print(f"[-] File not found: {target}")
        sys.exit(1)

    binary_data = bytearray(target.read_bytes())
    pe_offset = verify_pe_header(binary_data)
    print(f"[+] Valid Windows PE verified (PE header at {hex(pe_offset)})")

    # Example patch map restoring corrupted PE header / magic bytes identified in Ghidra
    header_patches = {
        0x00: b"MZ",
        pe_offset: b"PE\x00\x00",
    }
    repaired = apply_patches(binary_data, header_patches)

    out_path = target.with_name(f"{target.stem}_patched.exe")
    out_path.write_bytes(repaired)
    print(f"[+] Saved patched copy to: {out_path}")


if __name__ == "__main__":
    main()
