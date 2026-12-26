"""在仓库根目录运行 python3 check.py，对照目录、分类数量与 README。"""
from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
page = (ROOT / "index.html").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
cards = re.findall(r'<article class="card" data-cat="(\w+)">(.*?)</article>', page, re.S)
counts = Counter()
repos = []
for number, (category, body) in enumerate(cards, 1):
    counts[category] += 1
    assert f'class="no">{number:02d}</span>' in body, number
    repo = re.search(r'https://github\.com/wtsswt/([\w-]+)', body)[1]
    assert f'github.com/wtsswt/{repo})' in readme, repo
    if "github.io" in body:
        assert f'github.io/{repo}/' in body and f'github.io/{repo}/' in readme, repo
    repos.append(repo)

counts["all"] = len(cards)
buttons = re.findall(r'data-filter="(\w+)"[^>]*>.*?class="n">(\d+)', page)
assert cards and len(set(repos)) == len(cards)
assert dict(counts) == {key: int(value) for key, value in buttons}
print(f"{len(cards)} 个项目的编号、链接与分类计数一致")
