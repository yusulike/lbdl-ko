import json
from pathlib import Path

PATH = Path("translations/back.json")
data = json.loads(PATH.read_text(encoding="utf-8"))

TRANS = {
    "p167-b0": "참고문헌",
    "p179-b0": "색인",
}

for b in data:
    bid = b["id"]
    if bid in TRANS:
        b["allow_replace"] = True
        b["target"] = TRANS[bid]
    else:
        b["allow_replace"] = False
        b["target"] = ""

PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Updated {len(TRANS)} blocks in {PATH} (kept {len(data) - len(TRANS)} original)")
