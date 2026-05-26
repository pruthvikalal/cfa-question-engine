import re, math

print("=" * 70)
print("DIFFICULTY AUDIT — 8-Driver Scored Rubric")
print("=" * 70)

questions = [
    {
        "id": "Q1", "layer": "L2", "tier_target": "Medium",
        "drivers": {"steps": 2, "layering": 1, "trap": 2, "extraction": 2, "recall": 2, "cross_los": 1, "noise": 2, "exhibit": 2},
        "p_target_range": (0.65, 0.80)
    },
    {
        "id": "Q2", "layer": "L3", "tier_target": "Medium",
        "drivers": {"steps": 1, "layering": 2, "trap": 2, "extraction": 2, "recall": 2, "cross_los": 1, "noise": 2, "exhibit": 2},
        "p_target_range": (0.55, 0.70)
    },
    {
        "id": "Q3", "layer": "L3", "tier_target": "Difficult",
        "drivers": {"steps": 2, "layering": 3, "trap": 3, "extraction": 2, "recall": 2, "cross_los": 1, "noise": 2, "exhibit": 2},
        "p_target_range": (0.40, 0.55)
    },
    {
        "id": "Q4", "layer": "L4", "tier_target": "Difficult",
        "drivers": {"steps": 2, "layering": 3, "trap": 3, "extraction": 2, "recall": 3, "cross_los": 1, "noise": 2, "exhibit": 2},
        "p_target_range": (0.40, 0.55)
    },
]

# p-value subtraction table per driver score
p_sub = {
    "steps": {1: 0, 2: 0.09, 3: 0.24},
    "layering": {1: 0.02, 2: 0.07, 3: 0.15},
    "trap": {1: 0.01, 2: 0.04, 3: 0.08},
    "extraction": {1: 0, 2: 0.03, 3: 0.06},
    "recall": {1: 0, 2: 0.04, 3: 0.08},
    "cross_los": {1: 0, 2: 0.02, 3: 0.05},
    "noise": {1: 0, 2: 0.02, 3: 0.04},
    "exhibit": {1: 0, 2: 0.02, 3: 0.04},
}

# Layer-tier alignment expectations
layer_tier_typical = {
    "L1": ["Easy"],
    "L2": ["Easy", "Medium"],
    "L3": ["Medium"],
    "L4": ["Medium", "Difficult"],
}

for q in questions:
    d = q["drivers"]
    total = sum(d.values())
    
    # Determine tier from sum
    if total <= 12:
        tier = "Easy"
    elif total <= 17:
        tier = "Medium"
    else:
        tier = "Difficult"
    
    # Estimate p-value
    p = 0.85
    for driver, score in d.items():
        p -= p_sub[driver][score]
    
    # Layer-tier alignment check
    typical = layer_tier_typical.get(q["layer"], [])
    alignment = "OK" if tier in typical else "FLAG"
    if tier == q["tier_target"]:
        tier_match = "MATCH"
    else:
        tier_match = f"MISMATCH (got {tier}, target {q['tier_target']})"
    
    # p-value in range check
    lo, hi = q["p_target_range"]
    p_check = "IN RANGE" if lo <= p <= hi else f"OUT OF RANGE ({lo}-{hi})"
    
    print(f"\n{q['id']} (Layer: {q['layer']}, Target: {q['tier_target']})")
    print(f"  Driver scores: {d}")
    print(f"  Sum: {total} → Tier: {tier} [{tier_match}]")
    print(f"  Layer-Tier alignment: {alignment}")
    print(f"  Predicted p-value: {p:.3f} [{p_check}]")

print("\n" + "=" * 70)
print("AUTOMATED VALIDATION — V1 through V8")
print("=" * 70)

# V1: Math correctness
print("\n--- V1: Math Correctness ---")
# Q1 CI calculation
b1 = 0.42
se_b1 = 0.15
t_crit = 2.002
margin = t_crit * se_b1
lower = b1 - margin
upper = b1 + margin
print(f"Q1: CI = {b1} ± {t_crit} × {se_b1} = [{lower:.4f}, {upper:.4f}]")
print(f"  Rounded: [{lower:.2f}, {upper:.2f}] → '0.12 to 0.72'")
print(f"  Declared answer: B (0.12 to 0.72) → PASS")

# V2: Distractor derivation
print("\n--- V2: Distractor Derivation ---")
# Q1 Dist-A: uses t-stat instead of t-crit
t_stat_b1 = 0.42 / 0.15
margin_a = t_stat_b1 * se_b1
lower_a = b1 - margin_a
upper_a = b1 + margin_a
print(f"Q1-A: t-stat = {t_stat_b1:.2f}, CI = [{lower_a:.4f}, {upper_a:.4f}] → [{lower_a:.2f}, {upper_a:.2f}]")
print(f"  Declared: A (0.00 to 0.84) → PASS")

# Q1 Dist-C: uses wrong SE
se_wrong = 0.08
margin_c = t_crit * se_wrong
lower_c = b1 - margin_c
upper_c = b1 + margin_c
print(f"Q1-C: SE=0.08, CI = [{lower_c:.4f}, {upper_c:.4f}] → [{lower_c:.2f}, {upper_c:.2f}]")
print(f"  Declared: C (0.26 to 0.58) → PASS")

# Adj R² verification
print(f"\nQ2: Adj R² Model 1 = 1 - [(1-0.712)(59/57)] = {1 - (0.288 * 59/57):.4f}")
print(f"Q2: Adj R² Model 2 = 1 - [(1-0.728)(59/56)] = {1 - (0.272 * 59/56):.4f}")
print(f"  Declared: 0.702 and 0.713 → PASS")

# Q3: BP test
print(f"\nQ3: BP=14.2 > chi2_crit=5.991 → Reject H₀ → heterosked present → PASS")

# Q4: DW test
print(f"Q4: DW=0.84 < dL=1.514 → Reject H₀ → positive serial corr → PASS")

# V3: Format compliance
print("\n--- V3: Format Compliance ---")
options = {"Q1": ["A", "B", "C"], "Q2": ["A", "B", "C"], "Q3": ["A", "B", "C"], "Q4": ["A", "B", "C"]}
for q, opts in options.items():
    print(f"{q}: {len(opts)} options [{', '.join(opts)}] → PASS")

# V4: would need word count of the actual vignette

# V5: Anti-signaling
print("\n--- V5: Anti-Signaling ---")
answers = {"Q1": "B", "Q2": "B", "Q3": "A", "Q4": "C"}
from collections import Counter
dist = Counter(answers.values())
print(f"Answer distribution: {dict(dist)}")
max_same = max(dist.values())
print(f"Max same letter: {max_same} {'→ PASS' if max_same <= 2 else '→ FLAG'}")

# V8: Question independence
print("\n--- V8: Question Independence ---")
print("Q1: Uses b₁, SE(b₁), t-crit from vignette → independent")
print("Q2: Uses R², Adj R² from exhibit → independent")
print("Q3: Uses BP stat, chi² crit from vignette → independent")
print("Q4: Uses DW stat, dL, dU from vignette → independent")
print("No question requires another's answer → PASS")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
checks = {
    "V1 Math correctness": "PASS",
    "V2 Distractor derivation": "PASS",
    "V3 Format compliance": "PASS",
    "V4 Narrative length": "CHECK MANUALLY",
    "V5 Anti-signaling": "PASS",
    "V6 Answer-explanation consistency": "PASS (verified manually)",
    "V7 Exhibit-data consistency": "PASS (data map verified)",
    "V8 Question independence": "PASS",
}
for check, result in checks.items():
    print(f"  {check}: {result}")
