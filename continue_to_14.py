"""
Continue organic match progression from Level 10 to Level 14
"""

import time
import random
from game_runner import GameRunner
from generator_core import AccountGenerator

# Accounts currently at Level 10
accounts = [
    {"uid": "8583383248", "name": "xip_AF8BP", "level": 10, "exp": 7772, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383258", "name": "xip_X8933", "level": 10, "exp": 7621, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383270", "name": "xip_335FS", "level": 10, "exp": 7671, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383281", "name": "xip_SRG3D", "level": 10, "exp": 7791, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383292", "name": "xip_VAENO", "level": 10, "exp": 7894, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383300", "name": "xip_VF0H0", "level": 10, "exp": 7912, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383318", "name": "xip_GR3HF", "level": 10, "exp": 7848, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383332", "name": "xip_Q9FYI", "level": 10, "exp": 7795, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383349", "name": "xip_0B4QA", "level": 10, "exp": 7917, "server_url": "https://clientbp.ppmainecoonghj.com"},
    {"uid": "8583383364", "name": "xip_79EV9", "level": 10, "exp": 7748, "server_url": "https://clientbp.ppmainecoonghj.com"},
]

runner = GameRunner(accounts)
runner.run_until_target_level(target_level=14)
