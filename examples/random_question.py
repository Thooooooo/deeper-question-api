"""Print one random DEEPER question.  pip install requests && python random_question.py [--lang vi] [--level 4,5]"""
import argparse

import requests

API = "https://game.dientuductho.com/api/question"

parser = argparse.ArgumentParser()
parser.add_argument("--lang", choices=["en", "vi"])
parser.add_argument("--level", help="comma separated, 1-5")
parser.add_argument("--category", help="e.g. love,family")
args = parser.parse_args()

params = {k: v for k, v in vars(args).items() if v}
res = requests.get(API, params=params, timeout=10)
res.raise_for_status()
q = res.json()
print(f"[{q['level_name']} · {q['category']}] {q['question']}")
if "vi" in q:
    print(q["vi"])
