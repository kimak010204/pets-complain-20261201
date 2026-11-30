import json, subprocess, sys, itertools, re

BRIEF = open('/home/hatch/workspace/makefun/batch-20261201-0244-new/brief-u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.txt').read()
# Extract judge brief verbatim: from "You are a comedy judge" to end of criteria section
start = BRIEF.index("You are a comedy judge")
end = BRIEF.index("Two complaints are almost never equally funny.")
judge = BRIEF[start:end] + "Two complaints are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

CANDS = {
 "A": "He watches videos of other cats on his phone while I'm right here, unemployed and gorgeous.",
 "B": "She moved my favourite sunspot three inches to the left with a laundry basket and expects me to just cope.",
 "C": "He rearranged the furniture and now my 3 a.m. sprint route has a chair in it. I hit it. He laughed.",
 "D": "She says 'who's a good boy' to the neighbour's dog, in front of me, in my own garden.",
 "E": "He leaves for 'five minutes' and comes back smelling like another dog's birthday party.",
 "F": "He buys me a bed, then gets offended when I sleep on the cold floor he mops every day.",
 "G": "I bring him a mouse and he screams like I'm the one who broke into the house.",
 "H": "She kisses my head, then immediately wipes her mouth like I taste of something.",
}

def duel(x, y):
    prompt = judge + f"\n\nEntry A: {CANDS[x]}\n\nEntry B: {CANDS[y]}\n\nWhich entry is funnier as a complaint from a pet about its human? Reply with exactly: WINNER: A or WINNER: B, then MARGIN: 1-5, then one short sentence why."
    r = subprocess.run(['/home/hatch/workspace/custom-connectors/custom.mistral/bin/mistral.py','ask','zai-glm-5-3-flash',prompt], capture_output=True, text=True, timeout=300)
    out = (r.stdout + r.stderr).strip()
    m = re.search(r'WINNER:\s*([AB])', out, re.I)
    mg = re.search(r'MARGIN:\s*([1-5])', out)
    if not m: return None, None, out[:400]
    return m.group(1).upper(), int(mg.group(1)) if mg else 3, out[:400]

scores = {k: 0.0 for k in CANDS}
wins = {k: 0 for k in CANDS}
log = []
pairs = list(itertools.combinations(CANDS, 2))
# Round-robin, both orders, but 8 cands = 28 pairs x 2 = 56 calls; too many. Use Swiss-lite: each candidate plays 4 random-ish opponents both ways.
import random
random.seed(7)
opps = {k: random.sample([o for o in CANDS if o != k], 4) for k in CANDS}
played = set()
for k in CANDS:
    for o in opps[k]:
        pair = tuple(sorted((k,o)))
        if pair in played: continue
        played.add(pair)
        for (x,y) in [(k,o),(o,k)]:
            w, mg, raw = duel(x,y)
            if w is None:
                log.append(f"{x} vs {y}: NO VERDICT :: {raw}"); continue
            winner = x if w=='A' else y
            loser = y if w=='A' else x
            pts = 0.5 + 0.1*mg
            scores[winner]+=pts; scores[loser]+=(1-pts); wins[winner]+=1
            log.append(f"{x} vs {y}: winner {winner} margin {mg}")
            print(log[-1], flush=True)
print("\n=== SCORES ===")
for k in sorted(scores, key=scores.get, reverse=True):
    print(f"{k}: {scores[k]:.2f} wins={wins[k]} :: {CANDS[k]}")
print("\n=== LOG ===")
print("\n".join(log))
