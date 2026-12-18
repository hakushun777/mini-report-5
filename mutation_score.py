import json

with open("mutants/mutmut-cicd-stats.json") as f:
    s = json.load(f)

score = s["killed"] / s["total"] * 100
print(f"killed: {s['killed']} / total: {s['total']}  (survived: {s['survived']})")
print(f"Mutation score: {score:.1f}%")
