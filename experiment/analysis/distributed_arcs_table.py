"""Build a per-post table of the six distributed evaluation arcs with every LLM selector's decision.

For the qualitative analysis of why distributed arcs are detected equally with and without history.
Reads frozen eval results only; makes no API calls.

Output: experiment/results/eval/distributed_arcs_posts.csv
Run from the repo root: python3 experiment/analysis/distributed_arcs_table.py
"""
import csv
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVAL = ROOT / "experiment/results/eval"
RAW = ROOT / "experiment/results/raw"
POSTS = ROOT / "corpus/epskel_v1/posts_v2.csv"
DISTRIBUTED = ["TB-01", "TB-02", "TB-03", "TB-05", "TB-06", "TB-08"]

# (column prefix, scores file glob, raw directory, model whose raw calls produced the scores file)
RUNS = [
    ("open_D0", "scores_S3-open_D0_dbedaf8801.csv", "eval_S3-open_D0_open", "qwen/qwen3.8-27b"),
    ("open_hist", "scores_S3-open_D3-nat_5c77e2bb21.csv", "eval_S3-open_D3-nat_open", "qwen/qwen3.8-27b"),
    ("blind_D0", "scores_S3-blind_D0_4fc1ded39b.csv", "eval_S3-blind_D0_blind", "qwen/qwen3.8-27b"),
    ("blind_hist", "scores_S3-blind_D3-nat_34aa0e2639.csv", "eval_S3-blind_D3-nat_blind", "qwen/qwen3.8-27b"),
    ("com_D0", "scores_S3-com_D0_7b84bcc882.csv", "eval_S3-com_D0_com", "google/gemini-3.1-pro-preview"),
    ("com_hist", "scores_S3-com_D3-nat_d8a596bb48.csv", "eval_S3-com_D3-nat_com", "google/gemini-3.1-pro-preview"),
]


def load_rationales(raw_dir: str, model: str) -> dict:
    """post_id -> short_rationale from the latest parseable call of the given model."""
    best = {}
    for f in glob.glob(str(RAW / raw_dir / "*.json")):
        j = json.load(open(f))
        if j["params"]["model"] != model:
            continue
        resp = j.get("response") or {}
        try:
            content = resp["choices"][0]["message"]["content"]
            text = content.strip()
            if text.startswith("```"):  # Gemini wraps its JSON in a code fence
                text = text.split("\n", 1)[1].rsplit("```", 1)[0]
            rationale = json.loads(text).get("short_rationale", "")
        except (KeyError, IndexError, TypeError, ValueError):
            continue
        created = resp.get("created", 0)
        if j["tag"] not in best or created > best[j["tag"]][0]:
            best[j["tag"]] = (created, rationale)
    return {k: v[1] for k, v in best.items()}


def main() -> None:
    posts = [r for r in csv.DictReader(open(POSTS)) if r["arc_id"] in DISTRIBUTED]
    posts.sort(key=lambda r: (r["arc_id"], int(r["arc_position"])))
    ids = {r["post_id"] for r in posts}
    key = {(r["arc_id"], r["arc_position"]): r for r in csv.DictReader(open(ROOT / "corpus/epskel_v1/arc_key_v2.csv"))}

    cols = {}
    for prefix, scores, raw_dir, model in RUNS:
        sc = {r["post_id"]: r for r in csv.DictReader(open(EVAL / scores)) if r["post_id"] in ids}
        rat = load_rationales(raw_dir, model)
        cols[prefix] = (sc, rat)

    out = EVAL / "distributed_arcs_posts.csv"
    fields = ["arc_id", "arc_position", "is_signal", "arc_role", "legal_relevance_focus", "post_id", "timestamp", "text"]
    for prefix, *_ in RUNS:
        fields += [f"{prefix}_decision", f"{prefix}_score", f"{prefix}_decisive_posts", f"{prefix}_rationale"]
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for p in posts:
            k = key[(p["arc_id"], p["arc_position"])]
            row = {
                "arc_id": p["arc_id"], "arc_position": p["arc_position"], "is_signal": k["is_signal"],
                "arc_role": p["arc_role"], "legal_relevance_focus": k["legal_relevance_focus"],
                "post_id": p["post_id"], "timestamp": p["timestamp"], "text": p["text"],
            }
            for prefix, (sc, rat) in cols.items():
                s = sc.get(p["post_id"])
                row[f"{prefix}_decision"] = s["decision"] if s else "not scored"
                row[f"{prefix}_score"] = s["retention_score"] if s else ""
                row[f"{prefix}_decisive_posts"] = s["decisive_posts_json"] if s else ""
                row[f"{prefix}_rationale"] = rat.get(p["post_id"], "")
            w.writerow(row)
    print(f"wrote {out} ({len(posts)} posts)")


if __name__ == "__main__":
    main()
