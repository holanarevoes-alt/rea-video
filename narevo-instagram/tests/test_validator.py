import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "agents"))
from validator import validate_text

def test_ok_claim():
    r = validate_text("Protege el lomo de la lluvia.")
    assert r["ok"] is True

def test_reject_patas():
    r = validate_text("Cubre las 4 patas del perro.")
    assert r["ok"] is False

def test_reject_seco():
    r = validate_text("Perro seco de pies a cabeza.")
    assert r["ok"] is False

def test_reject_seguridad():
    r = validate_text("Garantiza seguridad en la noche.")
    assert r["ok"] is False
