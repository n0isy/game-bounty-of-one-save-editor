#!/usr/bin/env python3
import argparse, json
from pathlib import Path
from configparser import ConfigParser

def xor_repeat(data: bytes, key: bytes) -> bytes:
    klen = len(key)
    return bytes(b ^ key[i % klen] for i, b in enumerate(data))

def json_to_ini(obj) -> ConfigParser:
    """Build INI with sections [ints], [floats], [strings] => key=value"""
    cfg = ConfigParser(interpolation=None)
    cfg.optionxform = str  # preserve case

    for sect in ("ints", "floats", "strings"):
        if sect in obj:
            keys = obj[sect].get("keys", [])
            vals = obj[sect].get("values", [])
            if len(keys) != len(vals):
                raise ValueError(f"Section '{sect}' has mismatched keys/values lengths.")
            cfg.add_section(sect)
            for k, v in zip(keys, vals):
                if sect == "floats":
                    # Preserve full precision when round-tripping
                    cfg.set(sect, k, repr(float(v)))
                elif sect == "ints":
                    cfg.set(sect, k, str(int(v)))
                else:  # strings
                    cfg.set(sect, k, v if isinstance(v, str) else str(v))
    return cfg

def main():
    ap = argparse.ArgumentParser(description="Decrypt save, parse JSON, write INI.")
    ap.add_argument("input", help="Encrypted save file path")
    ap.add_argument("-k", "--key", default="cheh", help="XOR key (default: cheh)")
    ap.add_argument("-o", "--out", help="Output INI path (default: <input>.ini)")
    args = ap.parse_args()

    inp = Path(args.input)
    out_ini = Path(args.out) if args.out else inp.with_suffix(".ini")
    key = args.key.encode("utf-8")

    ct = inp.read_bytes()
    pt = xor_repeat(ct, key)

    text = pt.decode('utf-8')
    obj = json.loads(text)

    cfg = json_to_ini(obj)
    with out_ini.open("w", encoding="utf-8") as f:
        cfg.write(f)

    print(f"Wrote INI: {out_ini}")

if __name__ == "__main__":
    main()
