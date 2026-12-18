"""
Standalone Like Dispatcher and Profile Verification for Target UID 3006053690
"""

import time
import requests
import urllib3
from typing import Dict, Any, Tuple
from generator_core import AccountGenerator, GarenaClient, create_proto, decode_protobuf_dict, AES, pad, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TARGET_UID = 3006053690


def get_player_profile(client: GarenaClient, jwt_token: str) -> Dict[str, Any]:
    """Queries target player profile and returns info including like count"""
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

    req_proto = create_proto({1: TARGET_UID})
    cipher = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    payload = cipher.encrypt(pad(req_proto, AES.block_size))

    try:
        r = requests.post(f"{base_url}/GetPlayerBriefInfo", headers=hdrs, data=payload, verify=False, timeout=5)
        if r.status_code == 200 and len(r.content) > 10:
            for off in [0, 64, 48, 32, 16, 8, 4]:
                if off >= len(r.content): continue
                parsed = decode_protobuf_dict(r.content[off:])
                info1 = parsed.get("1", {}).get("data") if isinstance(parsed.get("1"), dict) else parsed.get("1")
                if isinstance(info1, dict):
                    likes = info1.get("15")
                    name = info1.get("3")
                    level = info1.get("6")
                    return {"name": name, "level": level, "likes": likes}
    except Exception as e:
        print(f"Profile fetch error: {e}")
    return {}


def send_like_to_player(jwt_token: str, target_uid: int) -> bool:
    """Dispatches /LikeProfile request to Garena server"""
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
    cipher_show = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    enc_show = cipher_show.encrypt(pad(show_proto, AES.block_size))
    try:
        requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=enc_show, verify=False, timeout=4)
    except Exception:
        pass

    # Step 2: Call /LikeProfile
    like_proto = create_proto({1: target_uid, 2: "BD"})
    cipher_like = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
    enc_like = cipher_like.encrypt(pad(like_proto, AES.block_size))

    try:
        r = requests.post(f"{base_url}/LikeProfile", headers=hdrs, data=enc_like, verify=False, timeout=4)
        return r.status_code == 200
    except Exception:
        return False


def main():
    print("=" * 65)
    print(f"🎯 OB56 LIVE LIKE VERIFICATION FOR PLAYER UID: {TARGET_UID}")
    print("=" * 65)

    client = GarenaClient()
    acc_session = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc_session:
        print("Failed to get session!")
        return

    jwt_token = acc_session["jwt_token"]
    before_prof = get_player_profile(client, jwt_token)
    before_likes = before_prof.get("likes", "N/A")
    name = before_prof.get("name", "BD%RIAD.FF")

    print(f"Player Name: {name} | Initial Server Likes: {before_likes}")

    print("\nSending 10 Like Requests to /LikeProfile...")
    for i in range(1, 11):
        ok = send_like_to_player(jwt_token, TARGET_UID)
        print(f" {i:2d}. Request #{i} -> Status: {'HTTP 200 ✅' if ok else 'FAILED ❌'}")
        time.sleep(0.2)

    time.sleep(2.0)
    after_prof = get_player_profile(client, jwt_token)
    after_likes = after_prof.get("likes", "N/A")

    print("\n" + "=" * 65)
    print(f"📊 VERIFICATION RESULTS FOR {name} (UID: {TARGET_UID})")
    print(f"   Before Likes: {before_likes} | After Likes: {after_likes}")
    print("=" * 65)


if __name__ == "__main__":
    main()
