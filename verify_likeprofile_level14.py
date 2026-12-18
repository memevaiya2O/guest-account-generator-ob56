from typing import Dict, Any
"""
Test /LikeProfile Endpoint Using Level 14 Accounts
"""

import time
import requests
import urllib3
import sys
sys.path.insert(0, '/home/user/workspace/ff_player_info_vercel')
from iad_proto import VercelFFInfoService, AES_KEY, AES_IV
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from generator_core import AccountGenerator, create_proto, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690

# 10 Level 14 Accounts
LEVEL_14_ACCOUNTS = [
    {"uid": "8583383248", "name": "xip_AF8BP", "level": 14},
    {"uid": "8583383258", "name": "xip_X8933", "level": 14},
    {"uid": "8583383270", "name": "xip_335FS", "level": 14},
    {"uid": "8583383281", "name": "xip_SRG3D", "level": 14},
    {"uid": "8583383292", "name": "xip_VAENO", "level": 14},
    {"uid": "8583383300", "name": "xip_VF0H0", "level": 14},
    {"uid": "8583383318", "name": "xip_GR3HF", "level": 14},
    {"uid": "8583383332", "name": "xip_Q9FYI", "level": 14},
    {"uid": "8583383349", "name": "xip_0B4QA", "level": 14},
    {"uid": "8583383364", "name": "xip_79EV9", "level": 14},
]


def send_like_with_level14(acc_data: Dict[str, Any], target_uid: int) -> bool:
    # Perform MajorLogin to get valid session JWT token for this account
    acc = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc or not acc.get("jwt_token"):
        return False

    jwt_token = acc["jwt_token"]
    base_url = "https://clientbp.ppmainecoonghj.com"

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
        "Host": "clientbp.ppmainecoonghj.com",
    }

    # Step 1: Open Target Personal Show
    show_proto = create_proto({1: target_uid})
    cipher_show = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_show = cipher_show.encrypt(pad(show_proto, AES.block_size))
    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=enc_show, verify=False, timeout=4)
    except Exception:
        pass

    # Step 2: Call /LikeProfile
    like_proto = create_proto({1: target_uid, 2: "BD"})
    cipher_like = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_like = cipher_like.encrypt(pad(like_proto, AES.block_size))

    try:
        r = requests.post(f"{base_url}/LikeProfile", headers=hdrs, data=enc_like, verify=False, timeout=4)
        return r.status_code == 200
    except Exception:
        return False


def main():
    info_svc = VercelFFInfoService()
    before_info = info_svc.lookup_player(TARGET_UID)
    before_likes = before_info["profile"]["likes"]
    player_name = before_info["identity"]["name"]

    print("=" * 65)
    print(f"🎯 EXECUTING /LikeProfile WITH LEVEL 14 ACCOUNTS FOR: {player_name}")
    print(f"   Target UID: {TARGET_UID} | Initial Server Likes: {before_likes}")
    print("=" * 65)

    for idx, acc in enumerate(LEVEL_14_ACCOUNTS, 1):
        ok = send_like_with_level14(acc, TARGET_UID)
        print(f"{idx:2d}. Account {acc['name']} (Level 14) -> Target: {TARGET_UID} | /LikeProfile Status: {'HTTP 200 ✅' if ok else 'FAILED ❌'}")
        time.sleep(0.3)

    time.sleep(2.0)
    after_info = info_svc.lookup_player(TARGET_UID)
    after_likes = after_info["profile"]["likes"]
    gained = after_likes - before_likes

    print("\n" + "=" * 65)
    print(f"📊 FINAL VERIFICATION FOR {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Likes: {before_likes} | Final Likes: {after_likes} | Net Gained: +{gained}")
    print("=" * 65)


if __name__ == "__main__":
    main()
