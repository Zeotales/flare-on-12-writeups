"""
Flare-On 12 - Stage 01: Drill Baby Drill!
Static solver reconstructing bear_sum from level name lengths and decoding the XOR flag.
"""

LEVEL_NAMES = [
    "California",
    "Ohio",
    "Death Valley",
    "Mexico",
    "The Grand Canyon",
]

ENCODED_FLAG = (
    b"\xd0\xc7\xdf\xdb\xd4\xd0\xd4\xdc\xe3\xdb\xd1\xcd\x9f\xb5\xa7\xa7"
    b"\xa0\xac\xa3\xb4\x88\xaf\xa6\xaa\xbe\xa8\xe3\xa0\xbe\xff\xb1\xbc\xb9"
)


def generate_flag_text(bear_sum: int) -> str:
    key = bear_sum >> 8
    decoded_chars = [
        chr(byte ^ (key + idx)) for idx, byte in enumerate(ENCODED_FLAG)
    ]
    return "".join(decoded_chars)


def main() -> None:
    bear_sum = 1
    for name in LEVEL_NAMES:
        bear_sum *= len(name)

    flag = generate_flag_text(bear_sum)
    print(f"[+] Calculated bear_sum: {bear_sum} (key = {bear_sum >> 8})")
    print(f"[+] Recovered Flag: {flag}")


if __name__ == "__main__":
    main()
