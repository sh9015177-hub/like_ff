import base64
from brand import HEX_TOOL
import json
import os
import sys

from proto_utils import aes_decrypt, clean_hex, decode_pb_recursive

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PAYLOADS_FILE = os.path.join(BASE_DIR, "payloads.json")


def load_cfg():
    with open(PAYLOADS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_cfg(cfg):
    with open(PAYLOADS_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)


def main():
    cfg = load_cfg()
    ml = cfg["major_login"]
    key = base64.b64decode(ml["aes_key_b64"])
    iv = base64.b64decode(ml["aes_iv_b64"])

    print(f"\n=== {HEX_TOOL} ===")
    print("1. Decode Hex (AES + Protobuf)")
    print("2. Inject Craftland Follow Hex")
    print("3. Inject Craftland Map Like Hex")
    print("4. Inject Match Create / Start TCP Hex")
    print("5. Inject MajorLogin Custom Hex")
    print("6. Inject UDP Move / Fire / Hit Hex")
    ch = input("\nSelect [1-6]: ").strip()

    if ch == "1":
        raw = clean_hex(input("Paste Hex: ").strip())
        dec = aes_decrypt(raw, key, iv)
        buf = dec if dec else raw
        print("\nDecrypted Hex:", buf.hex())
        print("Protobuf JSON:\n", json.dumps(decode_pb_recursive(buf), indent=2, ensure_ascii=False))
    elif ch == "2":
        ep = input("Endpoint [Enter=/SubscribeWorkshopAuthor]: ").strip() or "/SubscribeWorkshopAuthor"
        hx = input("Follow Hex: ").strip()
        enc = input("Already encrypted? (y/N): ").strip().lower() == "y"
        cfg["craftland_payloads"]["follow"].update({"endpoint": ep, "payload_hex": hx, "is_encrypted": enc})
        save_cfg(cfg)
        print("Saved Follow Hex -> payloads.json ✓")
    elif ch == "3":
        ep = input("Endpoint [Enter=/LikeWorkshopMap]: ").strip() or "/LikeWorkshopMap"
        hx = input("Like Hex: ").strip()
        enc = input("Already encrypted? (y/N): ").strip().lower() == "y"
        cfg["craftland_payloads"]["like"].update({"endpoint": ep, "payload_hex": hx, "is_encrypted": enc})
        save_cfg(cfg)
        print("Saved Like Hex -> payloads.json ✓")
    elif ch == "4":
        c_hx = input("Create Team/Room TCP Hex (Enter=skip): ").strip()
        s_hx = input("Start Craftland Match TCP Hex (Enter=skip): ").strip()
        enc = input("Already encrypted? (y/N): ").strip().lower() == "y"
        if c_hx:
            cfg["craftland_payloads"]["match_create_tcp"].update({"payload_hex": c_hx, "is_encrypted": enc})
        if s_hx:
            cfg["craftland_payloads"]["match_start_tcp"].update({"payload_hex": s_hx, "is_encrypted": enc})
        save_cfg(cfg)
        print("Saved Match TCP Hex -> payloads.json ✓")
    elif ch == "5":
        ml_hx = input("MajorLogin Hex (Enter=clear): ").strip()
        cfg["major_login"]["custom_major_login_hex"] = ml_hx
        save_cfg(cfg)
        print("Saved MajorLogin Hex -> payloads.json ✓")
    elif ch == "6":
        m_hx = input("UDP Move Hex (Enter=skip): ").strip()
        f_hx = input("UDP Fire Hex (Enter=skip): ").strip()
        h_hx = input("UDP Hit Hex (Enter=skip): ").strip()
        f_cmd = input("Fire CMD int (Enter=keep): ").strip()
        h_cmd = input("Hit CMD int (Enter=keep): ").strip()
        if m_hx:
            cfg["craftland_payloads"]["udp_packets"]["move_sync_hex"] = m_hx
        if f_hx:
            cfg["craftland_payloads"]["udp_packets"]["fire_hex"] = f_hx
        if h_hx:
            cfg["craftland_payloads"]["udp_packets"]["hit_hex"] = h_hx
        if f_cmd.isdigit():
            cfg["craftland"]["fire_cmd"] = int(f_cmd)
        if h_cmd.isdigit():
            cfg["craftland"]["hit_cmd"] = int(h_cmd)
        save_cfg(cfg)
        print("Saved UDP Combat Hex -> payloads.json ✓")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
