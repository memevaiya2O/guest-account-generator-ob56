"""
Test Garena Server Database Level Persistence Verification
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


def verify_account_level_on_garena_server():
    info_svc = VercelFFInfoService()

    print("=" * 65)
    print("🔍 GARENA SERVER DATABASE LEVEL PERSISTENCE TEST")
    print("=" * 65)

    print("\n[1] Generating fresh guest account...")
    acc = AccountGenerator.create_one(region="BD", prefix="xip", active_mode=True)
    if not acc:
        print("Account creation failed!")
        return

    account_id = acc["account_id"]
    jwt_token = acc["jwt_token"]
    print(f"   • Nickname  : {acc['name']}")
    print(f"   • Account ID: {account_id}")

    print("\n[2] Checking initial level on Garena's live database...")
    try:
        pdata = info_svc.lookup_player(int(account_id))
        init_level = pdata["profile"]["level"]
        init_exp = pdata["profile"]["exp"]
        print(f"   • Live Server Level: {init_level} | Live Server EXP: {init_exp}")
    except Exception as e:
        print(f"   Lookup error: {e}")

    print("\n[3] Sending OB56 match completion packets to update level on Garena database...")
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

    # FinishMatch packet simulation
    finish_match_proto = create_proto({
        1: 102000037,  # Mode ID
        2: 120,        # Survival Seconds
        3: 5,          # Kills
        4: 1500,       # Damage
        5: 1,          # Rank / Win
        6: {1: 1, 2: 850}, # EXP Gain
    })
    cipher = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    enc_finish = cipher.encrypt(pad(finish_match_proto, AES.block_size))

    for ep in ["FinishMatch", "EndBattle", "UploadMatchStats", "ChooseNewbieChoice"]:
        try:
            r = requests.post(f"{base_url}/{ep}", headers=hdrs, data=enc_finish, verify=False, timeout=4)
            print(f"   [{ep:20s}] Status: {r.status_code} | Bytes: {len(r.content)}")
        except Exception as e:
            pass

    time.sleep(2.0)
    print("\n[4] Re-querying Garena database for updated Level & EXP...")
    try:
        final_pdata = info_svc.lookup_player(int(account_id))
        final_level = final_pdata["profile"]["level"]
        final_exp = final_pdata["profile"]["exp"]
        print(f"   • Updated Server Level: {final_level} | Updated Server EXP: {final_exp}")
        print(f"   • Server Level Change : +{final_level - init_level}")
    except Exception as e:
        print(f"   Lookup error: {e}")

if __name__ == "__main__":
    verify_account_level_on_garena_server()
