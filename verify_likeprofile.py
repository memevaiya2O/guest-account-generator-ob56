"""
Verify Like Profile Endpoint Execution and Server Counter Increment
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


def run_likeprofile_test():
    info_svc = VercelFFInfoService()
    before_info = info_svc.lookup_player(TARGET_UID)
    before_likes = before_info["profile"]["likes"]
    player_name = before_info["identity"]["name"]

    print("=" * 65)
    print(f"🎯 TESTING /LikeProfile FOR PLAYER: {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Like Count: {before_likes}")
    print("=" * 65)

    print("\nRegistering OB56 authenticated account...")
    acc = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc:
        print("Failed to register account!")
        return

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
    show_proto = create_proto({1: TARGET_UID})
    cipher_show = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_show = cipher_show.encrypt(pad(show_proto, AES.block_size))
    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=enc_show, verify=False, timeout=5)
    except Exception:
        pass

    # Step 2: Test Protobuf variations for /LikeProfile
    proto_variations = [
        create_proto({1: TARGET_UID}),
        create_proto({1: TARGET_UID, 2: "BD"}),
        create_proto({1: TARGET_UID, 2: 1}),
        create_proto({1: TARGET_UID, 2: "BD", 3: 1}),
    ]

    for idx, proto in enumerate(proto_variations, 1):
        cipher_like = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
        enc_like = cipher_like.encrypt(pad(proto, AES.block_size))
        r = requests.post(f"{base_url}/LikeProfile", headers=hdrs, data=enc_like, verify=False, timeout=5)
        print(f"\n[Attempt #{idx}] Proto: {proto.hex()} | HTTP Status: {r.status_code} | Bytes: {len(r.content)}")

        time.sleep(1.5)
        after_info = info_svc.lookup_player(TARGET_UID)
        after_likes = after_info["profile"]["likes"]
        gained = after_likes - before_likes
        print(f"   -> Server Like Count: {after_likes} (Gained: +{gained})")

        if gained > 0:
            print(f"\n🎉 SUCCESS! LIKES INCREMENTED BY +{gained}! Working Proto: {proto.hex()}")
            break

if __name__ == "__main__":
    run_likeprofile_test()
