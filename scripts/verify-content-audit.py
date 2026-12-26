"""Offline curriculum structure and corrected numerical example regressions."""
import ast
import inspect
import json
import math
import re
from pathlib import Path

if not __debug__:
    raise SystemExit("Run the audit without Python optimization to enable checks.")

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "src/content/docs"
chapters = sorted(p for p in DOCS.rglob("*.mdx") if p.parent != DOCS)
assert len(chapters) == 60
last = {}
mounted = {}
for chapter in chapters:
    text = chapter.read_text()
    parts = text.split("\n---\n", 1)
    assert len(parts) == 2, chapter
    body = re.sub(r"^import .*$", "", parts[1], flags=re.M).strip()
    assert len(body) >= 1500, (chapter, len(body))
    assert "|" in body or "```" in body or "<Mermaid" in body, chapter
    section = chapter.parent.name
    order = re.search(r"^  order: (\d+)$", parts[0], flags=re.M)
    assert order, chapter
    if section not in last or int(order[1]) > last[section][0]:
        last[section] = (int(order[1]), chapter)
    for tag in re.findall(r"<Quiz\b[^>]*>", body):
        assert "client:visible" in tag and f'section="{section}"' in tag, chapter
        assert section not in mounted, f"duplicate quiz in {chapter}"
        mounted[section] = chapter
    for block in re.findall(r"```python\n(.*?)```", body, flags=re.S):
        ast.parse(block, filename=str(chapter))

quizzes = sorted((ROOT / "public/data/quiz").glob("*.json"))
assert len(quizzes) == 11
assert set(last) == {p.stem for p in quizzes}
assert mounted == {key: chapter for key, (_, chapter) in last.items()}
count = 0
for quiz in quizzes:
    questions = json.loads(quiz.read_text())
    assert questions, quiz
    ids = set()
    for q in questions:
        assert q["id"] not in ids, quiz
        ids.add(q["id"])
        assert len(q["options"]) == 4 and len(set(q["options"])) == 4, (quiz, q)
        assert type(q["answer"]) is int and 0 <= q["answer"] < 4, (quiz, q)
        assert q["question"].strip() and q["explanation"].strip(), (quiz, q)
        count += 1
assert f"총 {count}문항" in (ROOT / "README.md").read_text()


def close(actual, expected):
    assert math.isclose(actual, expected, rel_tol=1e-8, abs_tol=1e-8), (actual, expected)


def clipped_objective(ratio, advantage, eps_low=0.20, eps_high=0.28):
    clipped = min(max(ratio, 1 - eps_low), 1 + eps_high)
    return min(ratio * advantage, clipped * advantage)


# Negative advantage needs the outer min, not an unconditional clipped ratio.
close(clipped_objective(1.5, 1, eps_high=0.20), 1.2)
close(clipped_objective(1.5, 1), 1.28)
close(clipped_objective(.5, -1), -.8)
close(clipped_objective(1.5, -1), -1.5)
grpo = (DOCS / "05-reasoning-rl/02-grpo.mdx").read_text()
assert "\\rho_{i,t}" in grpo and "1/T_i" not in grpo
assert "토큰별" in grpo and "1, -1, 1, -1" in grpo
dapo = (DOCS / "05-reasoning-rl/03-dapo-drgrpo.mdx").read_text()
# Check the classroom function without executing MDX or importing torch/TRL.
assert inspect.getsource(clipped_objective).strip() in dapo
assert "GSPO" in dapo and "1/|y_i|" in dapo
assert "scale_rewards" in dapo and '"none"' in dapo
# Terminal goal value is zero; the reward belongs to the incoming transition.
close(0 + .9 * 0, 0)
close(1 + .9 * 0, 1)
close(0 + .9 * 1, .9)
value = (DOCS / "01-rl-fundamentals/02-policy-value.mdx").read_text()
assert "V^\\pi(G)=0" in value and "V^\\pi(B) = 1 +" in value
# Sequence geometric ratio is not the raw sequence probability ratio.
close((1.44) ** (1 / 2), 1.2)
# KL can be positive even though one sampled log ratio is negative.
kl = (DOCS / "02-rl-meets-llm/03-kl-penalty.mdx").read_text()
assert "0.1927" in kl and r"\beta=0.02" in kl
assert math.log(.2 / .5) < 0
close(.8 * math.log(.8 / .5) + .2 * math.log(.2 / .5), .19274475702175753)
# Same per-token objective: response mean and token mean differ by lengths.
close((2 + 0) / 2, 1)
close((2 * 2 + 4 * 0) / 6, 2 / 3)
# Any-success probability assumes independent samples, not perfect selection.
bon = (DOCS / "10-infrastructure/03-bon-inference.mdx").read_text()
assert "0.5904" in bon and "0.8322" in bon
close(1 - (1 - .2) ** 4, .5904)
close(1 - (1 - .2) ** 8, .83222784)
# Finite positive SimPO margin still gives nonzero logistic loss.
assert math.log1p(math.exp(-2)) > 0
print(f"PASS: {len(chapters)} chapters, {len(quizzes)} mounted quizzes, {count} questions; numerical regressions")
