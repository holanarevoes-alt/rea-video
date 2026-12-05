import json, os, re

FACTS_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "product_facts.json")

def load_facts():
    with open(FACTS_PATH, encoding="utf-8") as f:
        return json.load(f)

def validate_text(text):
    facts = load_facts()
    forbidden = facts.get("forbidden_claims", [])
    text_l = text.lower()
    violations = [c for c in forbidden if c.lower() in text_l]
    # check coverage claims
    for bad in ["cubre las patas", "cubre barriga", "cubre la cabeza", "pies a cabeza", "sin barro", "evita accidentes", "garantiza seguridad"]:
        if bad in text_l:
            violations.append(bad)
    ok = len(violations) == 0
    return {"ok": ok, "violations": violations}

if __name__ == "__main__":
    import sys
    t = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    print(validate_text(t))
