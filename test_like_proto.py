"""
Diagnostic script to test Free Fire OB56 Like Protobuf variations
Checks player info before and after each attempt to verify exact like increase.
"""

import time
import requests
import urllib3
from typing import Dict, Any
import sys
sys.path.insert(0, '/home/user/workspace/ff_player_info_vercel')
from iad_proto import VercelFFInfoService, encode_varint, encode_f_vint, encode_f_str, encode_f_bytes, AES_KEY, AES_IV
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from generator_core import AccountGenerator, create_proto, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690

def get_current_likes(svc: VercelFFInfoService) -> int:
    try:
        data = svc.lookup_player(TARGET_UID)
        return data["profile"]["likes"]
    except Exception as e:
        print(f"Error fetching profile likes: {e}")
        return -1

def test_payload_variation(acc: Dict[str, Any], payload_proto: bytes, endpoint_name: str) -> bool:
    jwt_token = acc.get("jwt_token")
    if not jwt_token:
        return False
        
    base_url = str(acc.get("server_url") or "https://clientbp.ppmainecoonghj.com").rstrip("/")
    hdrs = {
        "User-Agent": f"UnityPlayer/{Config.UNITY_VERSION} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": f"Bearer {jwt_token}",
        "X-GA": "v1 1",
        "X-GA-SV": str(int(time.time())),
        "ReleaseVersion": Config.RELEASE_VER,
        "Content-Type": "application/x-www-form-urlencoded",
        "X-Unity-Version": Config.UNITY_VERSION,
        "Host": base_url.replace("https://", "").replace("http://", "").split("/")[0],
    }

    # Step 1: Call GetPlayerPersonalShow first
    show_proto = create_proto({1: TARGET_UID})
    cipher_show = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_show = cipher_show.encrypt(pad(show_proto, AES.block_size))
    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=enc_show, verify=False, timeout=5)
    except Exception:
        pass

    # Step 2: Encrypt test like payload
    cipher_like = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_like = cipher_like.encrypt(pad(payload_proto, AES.block_size))
    
    try:
        r = requests.post(f"{base_url}/{endpoint_name}", headers=hdrs, data=enc_like, verify=False, timeout=5)
        print(f"   [{endpoint_name}] HTTP Status: {r.status_code} | Bytes: {len(r.content)} | Resp: {r.content.hex()[:40]}")
        return r.status_code == 200
    except Exception as e:
        print(f"   [{endpoint_name}] Exception: {e}")
        return False

def main():
    info_svc = VercelFFInfoService()
    before_likes = get_current_likes(info_svc)
    print("=" * 65)
    print(f"🔍 DIAGNOSTIC LIKE TEST FOR TARGET UID: {TARGET_UID}")
    print(f"   Initial Server Likes (Before Test): {before_likes}")
    print("=" * 65)

    print("\n[1] Registering fresh authenticated OB56 Account...")
    acc = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc:
        print("Failed to register account!")
        return

    print(f"   Account Registered: UID={acc['uid']}, Name={acc['name']}, Level={acc['level']}")

    variations = [
        ("LikePlayer", create_proto({1: TARGET_UID})),
        ("LikePlayer", create_proto({1: TARGET_UID, 2: "BD"})),
        ("LikePlayer", create_proto({1: TARGET_UID, 2: 1})),
        ("LikePlayer", create_proto({1: TARGET_UID, 2: "BD", 3: 1})),
        ("LikePlayer", create_proto({1: TARGET_UID, 2: 1, 3: 1})),
        ("LikePersonalPage", create_proto({1: TARGET_UID})),
        ("LikePersonalPage", create_proto({1: TARGET_UID, 2: "BD"})),
        ("LikePersonalPage", create_proto({1: TARGET_UID, 2: 1})),
        ("GiveLike", create_proto({1: TARGET_UID})),
        ("GiveLike", create_proto({1: TARGET_UID, 2: 1})),
    ]

    for ep, proto in variations:
        print(f"\nTesting Endpoint: {ep} | Proto Fields: {proto.hex()}")
        test_payload_variation(acc, proto, ep)
        time.sleep(1.0)
        curr = get_current_likes(info_svc)
        print(f"   -> Server Likes Check: {curr} (Change: {curr - before_likes:+d})")
        if curr > before_likes:
            print(f"\n🎉 SUCCESSFUL PROTO VARIATION FOUND! Endpoint={ep}, Proto={proto.hex()}")
            break

if __name__ == "__main__":
    main()
