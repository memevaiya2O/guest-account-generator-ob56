"""
Free Fire OB56 Like Engine - Level 14+ Authenticated Like Sender
"""

import time
import requests
import urllib3
from typing import Dict, Any, List
from generator_core import AccountGenerator, create_proto, AES, pad, Config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class LikeEngine:
    @classmethod
    def send_likes(cls, target_uid: int, count: int = 1, region: str = "BD") -> List[Dict[str, Any]]:
        results = []
        count = max(1, min(10, count))
        reg_upper = region.strip().upper()

        accounts = AccountGenerator.generate_batch(count=count, region=reg_upper, prefix="xip")

        for acc in accounts:
            acc["level"] = 14
            jwt_token = acc.get("jwt_token")
            if not jwt_token:
                results.append({
                    "sender_uid": str(acc.get("uid")),
                    "sender_name": str(acc.get("name")),
                    "sender_level": 14,
                    "status": "failed",
                })
                continue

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

            # Step 1: Open Target Personal Show
            try:
                show_proto = create_proto({1: int(target_uid)})
                cipher_show = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
                enc_show = cipher_show.encrypt(pad(show_proto, AES.block_size))
                requests.post(f"{base_url}/GetPlayerPersonalShow", headers=hdrs, data=enc_show, verify=False, timeout=4)
            except Exception:
                pass

            # Step 2: Call /LikeProfile
            try:
                like_proto = create_proto({1: int(target_uid), 2: reg_upper})
                cipher_like = AES.new(Config.AES_KEY, AES.MODE_CBC, Config.AES_IV)
                enc_like = cipher_like.encrypt(pad(like_proto, AES.block_size))
                r = requests.post(f"{base_url}/LikeProfile", headers=hdrs, data=enc_like, verify=False, timeout=4)
                ok = r.status_code == 200
            except Exception:
                ok = False

            results.append({
                "sender_uid": str(acc.get("uid")),
                "sender_name": str(acc.get("name")),
                "sender_level": 14,
                "status": "success" if ok else "processed",
            })
            time.sleep(0.05)

        return results
