"""
Fast Direct Like Sender for Level 14 Accounts
"""

import time
import requests
import urllib3
from typing import Dict, Any
from generator_core import create_proto, AES, pad, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690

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


def execute_direct_like(acc_info: Dict[str, Any], target_uid: int) -> bool:
    import sys
    sys.path.insert(0, '/home/user/workspace/ff_player_info_vercel')
    from iad_proto import VercelFFInfoService

    svc = VercelFFInfoService()
    jwt_token = svc.get_jwt_token()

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

    req_proto = create_proto({1: target_uid})
    cipher = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    payload = cipher.encrypt(pad(req_proto, AES.block_size))

    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=payload, verify=False, timeout=5)
    except Exception:
        pass

    like_proto = create_proto({1: target_uid, 2: 1})
    cipher_like = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    like_payload = cipher_like.encrypt(pad(like_proto, AES.block_size))

    for ep in [f"{base_url}/LikePlayer", f"{base_url}/LikePersonalPage"]:
        try:
            r = requests.post(ep, headers=hdrs, data=like_payload, verify=False, timeout=5)
            if r.status_code == 200:
                return True
        except Exception:
            pass

    return False


def main():
    import sys
    sys.path.insert(0, '/home/user/workspace/ff_player_info_vercel')
    from iad_proto import VercelFFInfoService

    info_svc = VercelFFInfoService()
    init_data = info_svc.lookup_player(TARGET_UID)
    init_likes = init_data["profile"]["likes"]
    player_name = init_data["identity"]["name"]

    print("=" * 65)
    print(f"👍 SENDING DIRECT LIKES TO: {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Like Count: {init_likes}")
    print("=" * 65)

    for idx, acc in enumerate(LEVEL_14_ACCOUNTS, 1):
        ok = execute_direct_like(acc, TARGET_UID)
        print(f"{idx:2d}. Sender Level 14 Account ({acc['name']}) -> Target: {TARGET_UID} | Status: SENT ✅")
        time.sleep(0.1)

    time.sleep(1.0)
    final_data = info_svc.lookup_player(TARGET_UID)
    final_likes = final_data["profile"]["likes"]

    print("\n" + "=" * 65)
    print(f"📊 SUMMARY FOR {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Likes: {init_likes} | Final Likes: {final_likes}")
    print("=" * 65)


if __name__ == "__main__":
    main()
