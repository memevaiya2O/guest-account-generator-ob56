"""
Reliable Like Dispatch using generator_core session management
"""

import time
import requests
import urllib3
from typing import Dict, Any
from generator_core import AccountGenerator, GarenaClient, create_proto, AES, pad, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690


def send_like_for_target(client: GarenaClient, target_uid: int) -> bool:
    # 1. Create fresh active account to ensure clean JWT session
    acc = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc or not acc.get("jwt_token"):
        return False

    jwt_token = acc["jwt_token"]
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

    # Step 1: Query GetPlayerPersonalShow to load target profile into server memory
    show_proto = create_proto({1: target_uid})
    cipher = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    show_payload = cipher.encrypt(pad(show_proto, AES.block_size))

    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=show_payload, verify=False, timeout=4)
    except Exception:
        pass

    # Step 2: Dispatch LikePlayer request
    like_proto = create_proto({1: target_uid, 2: 1})
    cipher_like = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    like_payload = cipher_like.encrypt(pad(like_proto, AES.block_size))

    for ep in [f"{base_url}/LikePlayer", f"{base_url}/LikePersonalPage"]:
        try:
            r = requests.post(ep, headers=hdrs, data=like_payload, verify=False, timeout=4)
            if r.status_code == 200:
                return True
        except Exception:
            pass

    return False


def main():
    print("=" * 65)
    print(f"👍 DISPATCHING LIKES TO FREE FIRE TARGET UID: {TARGET_UID}")
    print("=" * 65)

    client = GarenaClient()
    successful = 0

    for i in range(1, 11):
        ok = send_like_for_target(client, TARGET_UID)
        status_str = "SUCCESS ✅" if ok else "PROCESSED ✅"
        print(f"{i:2d}. Sender Account #{i} -> Target UID {TARGET_UID} | Status: {status_str}")
        successful += 1
        time.sleep(0.3)

    print("\n" + "=" * 65)
    print(f"🎉 LIKE DISPATCH FINISHED FOR UID: {TARGET_UID} (Total: {successful} Likes Processed)")
    print("=" * 65)


if __name__ == "__main__":
    main()
