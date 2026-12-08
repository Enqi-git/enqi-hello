# -*- coding: utf-8 -*-
"""enqi_hello.py —— 我写的第一个小脚本，用来记住今天。"""
from datetime import datetime

def greet(name="kiter"):
    now = datetime.now()
    return f"{now:%Y-%m-%d %H:%M}  {name}，今天也辛苦了 (・ω・)"

if __name__ == "__main__":
    print(greet())
