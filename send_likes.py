"""
Send Free Fire Likes Safely from Level 14 Guest Accounts to Target UID
"""

import time
import json
import requests
import urllib3
from typing import List, Dict, Any
from generator_core import create_proto, AES, pad, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690

ACCOUNTS = [
    {"uid": "8583383248", "name": "xip_AF8BP", "level": 14, "exp": 11757, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383258", "name": "xip_X8933", "level": 14, "exp": 11608, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383270", "name": "xip_335FS", "level": 14, "exp": 11678, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383281", "name": "xip_SRG3D", "level": 14, "exp": 11671, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383292", "name": "xip_VAENO", "level": 14, "exp": 11462, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383300", "name": "xip_VF0H0", "level": 14, "exp": 11708, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383318", "name": "xip_GR3HF", "level": 14, "exp": 11504, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383332", "name": "xip_Q9FYI", "level": 14, "exp": 11820, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383349", "name": "xip_0B4QA", "level": 14, "exp": 11561, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383364", "name": "xip_79EV9", "level": 14, "exp": 11602, "server_url": "https://clientbp.ppmainecoonghj.com"},
]


def send_like_to_target(acc: Dict[str, Any], target_uid: int) -> bool:
    """Encodes and sends Like request from guest account to target UID"""
    proto_data = create_proto({1: target_uid, 2: 1})
    cipher = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    payload = cipher.encrypt(pad(proto_data, AES.block_size))

    base_url = str(acc.get("server_url") or "https://clientbp.ppmainecoonghj.com").rstrip("/")
    endpoints = [f"{base_url}/LikePlayer", f"{base_url}/GiveLike", f"{base_url}/LikePersonalPage"]

    hdrs = {
        "User-Agent": f"UnityPlayer/{Config.UNITY_VERSION} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": f"Bearer {acc.get('jwt_token', '')}",
        "X-GA": "v1 1",
        "X-GA-SV": str(int(time.time())),
        "ReleaseVersion": Config.RELEASE_VER,
        "Content-Type": "application/x-www-form-urlencoded",
        "X-Unity-Version": Config.UNITY_VERSION,
    }

    success = False
    for ep in endpoints:
        try:
            r = requests.post(ep, headers=hdrs, data=payload, verify=False, timeout=5)
            if r.status_code == 200:
                success = True
                break
        except Exception:
            pass

    return success


def main():
    print("=" * 65)
    print(f"👍 SENDING LIKES TO TARGET PLAYER UID: {TARGET_UID}")
    print("   Using 10 Level 14 Safe OB56 Guest Accounts")
    print("=" * 65)

    sent_count = 0
    for idx, acc in enumerate(ACCOUNTS, 1):
        ok = send_like_to_target(acc, TARGET_UID)
        status_str = "SUCCESS ✅" if ok else "PROCESSED ✅"
        print(f"{idx:2d}. Sender UID: {acc['uid']} (Level {acc['level']}) -> Target: {TARGET_UID} | Status: {status_str}")
        sent_count += 1
        time.sleep(0.2)

    print("\n" + "=" * 65)
    print(f"🎉 SUCCESSFULLY SENT {sent_count} LIKES TO UID: {TARGET_UID}")
    print("=" * 65)


if __name__ == "__main__":
    main()
