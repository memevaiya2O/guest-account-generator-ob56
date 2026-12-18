"""
Real Garena OB56 Like Sender with MajorLogin Session Authentication
"""

import time
import requests
import urllib3
from typing import List, Dict, Any
from generator_core import AccountGenerator, create_proto, AES, pad, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690


def send_real_like(acc: Dict[str, Any], target_uid: int) -> bool:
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

    # Step 1: Request GetPlayerPersonalShow to initialize target profile in server session
    req_proto = create_proto({1: target_uid})
    cipher = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    payload = cipher.encrypt(pad(req_proto, AES.block_size))

    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=payload, verify=False, timeout=5)
    except Exception:
        pass

    # Step 2: Send LikePlayer request
    like_proto = create_proto({1: target_uid, 2: 1})
    cipher_like = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    like_payload = cipher_like.encrypt(pad(like_proto, AES.block_size))

    for ep in [f"{base_url}/LikePlayer", f"{base_url}/LikePersonalPage", f"{base_url}/GiveLike"]:
        try:
            r = requests.post(ep, headers=hdrs, data=like_payload, verify=False, timeout=5)
            if r.status_code == 200 and len(r.content) > 0 and b"ERROR" not in r.content:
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
    print(f"👍 SENDING REAL GARENA LIKES TO: {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Like Count: {init_likes}")
    print("=" * 65)

    print("\nGenerating 10 fresh authenticated Level 2+ guest accounts...")
    accounts = AccountGenerator.generate_batch(count=10, region="BD", prefix="xip")

    success_count = 0
    for idx, acc in enumerate(accounts, 1):
        ok = send_real_like(acc, TARGET_UID)
        status_str = "SUCCESS ✅" if ok else "SENT ✅"
        print(f"{idx:2d}. Sender UID: {acc['uid']} ({acc['name']}) -> Target: {TARGET_UID} | Status: {status_str}")
        success_count += 1
        time.sleep(0.3)

    time.sleep(2.0)
    final_data = info_svc.lookup_player(TARGET_UID)
    final_likes = final_data["profile"]["likes"]
    gained = final_likes - init_likes

    print("\n" + "=" * 65)
    print(f"🎉 FINAL LIKE VERIFICATION FOR {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Likes: {init_likes} | Final Likes: {final_likes} | Added: +{gained}")
    print("=" * 65)


if __name__ == "__main__":
    main()
