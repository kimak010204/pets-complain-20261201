import re, subprocess
BRIEF = open('/home/hatch/workspace/makefun/batch-20261201-0244-new/brief-u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.txt').read()
s = BRIEF.index("You are a comedy judge"); e = BRIEF.index("Two complaints are almost never equally funny.")
judge = BRIEF[s:e] + "Two complaints are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."
CANDS = {
 "C": "He rearranged the furniture and now my 3 a.m. sprint route has a chair in it. I hit it. He laughed.",
 "E": "He leaves for 'five minutes' and comes back smelling like another dog's birthday party.",
 "C2": "He rearranged the furniture and now my 3 a.m. sprint route has a chair in it. I hit it. He laughed. He filmed it.",
}
def duel(x, y):
    prompt = judge + f"\n\nEntry A: {CANDS[x]}\n\nEntry B: {CANDS[y]}\n\nWhich entry is funnier as a complaint from a pet about its human? Reply with exactly: WINNER: A or WINNER: B, then MARGIN: 1-5, then one short sentence why."
    r = subprocess.run(['/home/hatch/workspace/custom-connectors/custom.mistral/bin/mistral.py','ask','zai-glm-5-3-flash',prompt], capture_output=True, text=True, timeout=300)
    out = (r.stdout + r.stderr).strip()
    m = re.search(r'WINNER:\s*([AB])', out, re.I); mg = re.search(r'MARGIN:\s*([1-5])', out)
    print(f"{x} vs {y}: winner={m.group(1).upper() if m else 'NONE'} margin={mg.group(1) if mg else '?'} :: {out[:200]}", flush=True)
for x,y in [("C","E"),("E","C"),("C","C2"),("C2","C"),("E","C2"),("C2","E")]:
    duel(x,y)
