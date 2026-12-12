"""A5. Do numbers travel by citation or by copying?
For each documented edge between two works that both carry ordinals on shared
post-Third expeditions: share of shared expeditions with the same ordinal."""
import pandas as pd
from collections import defaultdict, Counter
from lib import *
w, c = load(); S = build_schemes(w, c)
cit = pd.read_csv(os.path.join(DATA, "citations.csv"), dtype=str)
st = pd.read_csv(os.path.join(DATA, "stemma.csv"), dtype=str)
print("citations relations:", cit.relation.value_counts().to_dict())
print("citation confidence:", cit.confidence.value_counts().to_dict())
# agent -> works (to resolve cited_agent edges, compare with every work of that agent in the record)
wa = pd.read_csv(os.path.join(DATA, "work_agents.csv"), dtype=str)
agent_works = defaultdict(list)
for _, r in wa.iterrows():
    if r["role"] in ("author", "compiler"): agent_works[r["agent_id"]].append(r["work_id"])
def agree(a, b):
    sa, sb = S.get(a), S.get(b)
    if not sa or not sb: return None
    shared = [e for e in POST3 if sa.ordinals.get(e) and sb.ordinals.get(e)]
    if not shared: return None
    same = sum(1 for e in shared if sa.ordinals[e] & sb.ordinals[e])
    return same, len(shared)
rows = []
for _, r in cit.iterrows():
    child = r["citing_work_id"]
    if isinstance(r["cited_work_id"], str):
        res = agree(child, r["cited_work_id"])
        if res: rows.append((r["relation"], r["confidence"], child, r["cited_work_id"], *res))
    elif isinstance(r["cited_agent_id"], str):
        # best-matching work by that agent (the cited author's own count)
        best = None
        cand = []
        for wid in agent_works.get(r["cited_agent_id"], []):
            if wid == child or wid not in S: continue
            res = agree(child, wid)
            if not res: continue
            m = S[wid].meta
            cand.append(((m.get("verification_level") == "full_text"), res[1], -(m.get("year") or 9999), wid, res))
        if cand:
            cand.sort(reverse=True)
            _, _, _, wid, res = cand[0]
            best = (wid, *res)
        if best: rows.append((r["relation"], r["confidence"], child, best[0], best[1], best[2]))
for _, r in st.iterrows():
    if isinstance(r.get("parent_work_id"), str):
        res = agree(r["child_work_id"], r["parent_work_id"])
        if res: rows.append(("stemma:" + str(r["basis"]), "stemma", r["child_work_id"], r["parent_work_id"], *res))
df = pd.DataFrame(rows, columns=["relation", "confidence", "child", "parent", "same", "shared"])
df["full"] = df.same == df.shared
df["rate"] = df.same / df.shared
grp = {"copies":"copying","reprints":"copying","same_series":"copying","abridges":"revision/abridgment","revises":"revision/abridgment",
       "follows":"declared following","cites":"citation","names":"citation","quotes":"citation","bibliography":"citation","reading_list":"citation",
       "parallel":"parallel","same_author":"same author"}
df["kind"] = df.relation.map(lambda x: "stemma (descent)" if x.startswith("stemma") else grp.get(x, x))
out = df.groupby("kind").agg(edges=("full","size"), full_agreement=("full","mean"), slot_agreement=("rate","mean"),
                             slots_compared=("shared","sum")).sort_values("full_agreement", ascending=False)
print(out.round(2).to_string())
df.to_csv("out/a5_edges.csv", index=False)
print("\nGibbon as cited parent:")
print(df[df.parent.str.contains("gibbon")][["relation","child","parent","same","shared"]].to_string())
