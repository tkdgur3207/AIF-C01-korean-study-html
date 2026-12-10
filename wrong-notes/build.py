"""wrong.json(모의고사 원문) + notes.py(해설) + study.py(학습 모듈) → index.html"""
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from notes import N
from study import TOPICS, STUDY

from notes import D
import re
NOTE = open(os.path.join(here, "..", "AIF-C01_한국어_학습노트.txt"), encoding="utf-8").read().split("\n")

def cite(rng, sec, q):
    """인용이 원문과 글자 그대로 맞지 않으면 해당 줄의 원문으로 바꾼다."""
    a, b = (rng.split("-") + [rng])[:2]
    lines = [re.sub(r"^\s*(-\s+|■\s*)", "", l).strip() for l in NOTE[int(a) - 1:int(b)]]
    block = " ".join(x for x in lines if x)
    frags = [f.strip(" .") for f in q.split("…") if len(f.strip(" .")) >= 6]
    if not all(f in block for f in frags):
        q = block if len(block) <= 260 else block[:257].rsplit(" ", 1)[0] + " …"
    return dict(l=rng, s=sec, q=q)

src = json.load(open(sys.argv[1], encoding="utf-8"))
qs = []
for q in src:
    k = f"{q['exam']}-{q['num']}"
    n = N[k]
    assert isinstance(q["answer"], int), k
    for i in n["w"]:
        assert i != q["answer"] and i < len(q["options"]), (k, i)
    assert set(n["w"]) == set(range(len(q["options"]))) - {q["answer"]}, ("missing wrong reason", k)
    qs.append(dict(e=q["exam"], n=q["num"], q=q["q"], options=q["options"], answer=q["answer"],
                   t=n["t"], key=n["key"], why=n["why"], w={str(i): v for i, v in n["w"].items()},
                   nt=[cite(*x) for x in n.get("nt", [])], docs=[list(D[d]) for d in n.get("docs", [])],
                   more=n.get("more", []), flag=n.get("flag")))
assert len(qs) == len(N) == 56
totals = {3: 30, 4: 30, 5: 30, 6: 30, 7: 30, 8: 30, 9: 30, 10: 30}
scores = [[e, totals[e] - sum(1 for q in qs if q["e"] == e)] for e in totals]

j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
html = open(os.path.join(here, "template.html"), encoding="utf-8").read()
html = (html.replace("/*DATA*/", j(qs)).replace("/*TOPICS*/", j(TOPICS))
            .replace("/*STUDY*/", j(STUDY)).replace("/*SCORES*/", j(scores))
            .replace("/*RETEST*/", open(os.path.join(here, "retest.js"), encoding="utf-8").read()))
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(html)
print("ok", len(qs), scores)
