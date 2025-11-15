#!/usr/bin/env python3
import argparse, json
from pathlib import Path
from configparser import ConfigParser

def xor_repeat(data: bytes, key: bytes) -> bytes:
    klen = len(key)
    return bytes(b ^ key[i % klen] for i, b in enumerate(data))

def ini_to_json_obj(cfg: ConfigParser):
    obj = {}
    for sect in ("ints", "floats", "strings"):
        if cfg.has_section(sect):
            items = list(cfg.items(sect))  # preserves INI insertion order
            keys = [k for k, _ in items]
            if sect == "ints":
                values = [int(v.strip()) for _, v in items]
            elif sect == "floats":
                values = [float(v.strip()) for _, v in items]
            else:  # strings
                values = [v for _, v in items]
            obj[sect] = {"keys": keys, "values": values}
    return obj

def main():
    ap = argparse.ArgumentParser(description="Build compact JSON from INI and encrypt.")
    ap.add_argument("ini", help="Input INI path")
    ap.add_argument("-k", "--key", default="cheh", help="XOR key (default: cheh)")
    ap.add_argument("-o", "--out", help="Output encrypted path (default: <ini>.sav)")
    args = ap.parse_args()

    ini_path = Path(args.ini)
    out_path = Path(args.out) if args.out else ini_path.with_suffix(".sav")
    key = args.key.encode("utf-8")

    cfg = ConfigParser(interpolation=None)
    cfg.optionxform = str  # preserve case
    with ini_path.open("r", encoding="utf-8") as f:
        cfg.read_file(f)

    obj = ini_to_json_obj(cfg)

    # Compact JSON (no spaces), UTF-8 bytes
    json_bytes = json.dumps(obj, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

    ct = xor_repeat(json_bytes, key)
    out_path.write_bytes(ct)
    print(f"Wrote encrypted save: {out_path}")

if __name__ == "__main__":
    main()
