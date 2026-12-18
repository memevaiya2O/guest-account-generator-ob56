"""
Endpoint Scanner for Free Fire OB56 Player Like API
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

ENDPOINT_CANDIDATES = [
    "LikePlayerProfile",
    "LikeProfile",
    "GivePlayerLike",
    "SendLike",
    "SetPlayerLike",
    "LikeUser",
    "PlayerLike",
    "Like",
    "DoLike",
    "ClickLike",
    "LikeAccount",
    "PersonalShowLike",
    "PersonalShow/Like",
    "LikePersonalShow",
    "AddPlayerLike",
    "AddLike",
    "LikeRole",
    "LikeMember",
    "Player/Like",
    "Profile/Like",
]

def scan():
    print("Registering OB56 account for scanning...")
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

    proto = create_proto({1: TARGET_UID, 2: 1})
    cipher = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc = cipher.encrypt(pad(proto, AES.block_size))

    print(f"\nScanning {len(ENDPOINT_CANDIDATES)} candidates on {base_url}...")
    for ep in ENDPOINT_CANDIDATES:
        url = f"{base_url}/{ep}"
        try:
            r = requests.post(url, headers=hdrs, data=enc, verify=False, timeout=3)
            print(f"[{ep:20s}] Status: {r.status_code} | Resp: {r.text[:30]}")
            if r.status_code != 404:
                print(f"🎉 FOUND NON-404 ENDPOINT: {ep} -> Status: {r.status_code}, Body: {r.text[:50]}")
        except Exception as e:
            pass

if __name__ == "__main__":
    scan()
