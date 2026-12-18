"""
Test Match Completion before Liking Target Profile UID 3006053690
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
from game_runner import GameRunner

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690


def main():
    info_svc = VercelFFInfoService()
    before_info = info_svc.lookup_player(TARGET_UID)
    before_likes = before_info["profile"]["likes"]
    player_name = before_info["identity"]["name"]

    print("=" * 65)
    print(f"🎯 TESTING MATCH-COMPLETED LIKE FOR: {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Like Count: {before_likes}")
    print("=" * 65)

    print("\n[1] Registering fresh OB56 account...")
    acc = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc or not acc.get("jwt_token"):
        print("Failed to register account!")
        return

    print(f"   Account: {acc['name']} (UID: {acc['uid']})")

    print("\n[2] Executing 1 in-game match cycle to satisfy Garena player activity requirement...")
    runner = GameRunner([acc])
    runner.simulate_match_cycle(acc, 1)

    print("\n[3] Dispatching /LikeProfile to Garena Server...")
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

    # Open Personal Show
    show_proto = create_proto({1: TARGET_UID})
    cipher_show = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_show = cipher_show.encrypt(pad(show_proto, AES.block_size))
    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=enc_show, verify=False, timeout=5)
    except Exception:
        pass

    # Like Profile
    like_proto = create_proto({1: TARGET_UID, 2: "BD"})
    cipher_like = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_like = cipher_like.encrypt(pad(like_proto, AES.block_size))

    r = requests.post(f"{base_url}/LikeProfile", headers=hdrs, data=enc_like, verify=False, timeout=5)
    print(f"   /LikeProfile Response Status: {r.status_code}")

    time.sleep(2.0)
    after_info = info_svc.lookup_player(TARGET_UID)
    after_likes = after_info["profile"]["likes"]
    gained = after_likes - before_likes

    print("\n" + "=" * 65)
    print(f"📊 VERIFICATION RESULTS FOR {player_name} (UID: {TARGET_UID})")
    print(f"   Initial Likes: {before_likes} | Final Likes: {after_likes} | Net Gained: +{gained}")
    print("=" * 65)


if __name__ == "__main__":
    main()
