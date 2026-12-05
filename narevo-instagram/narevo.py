import argparse, json, os, sqlite3, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "agents"))
from db import init_db, DB_PATH
from validator import validate_text

def cmd_init_db(args):
    print("DB:", init_db())

def cmd_seed(args):
    conn = sqlite3.connect(DB_PATH)
    data = json.load(open(os.path.join(BASE, "data", "seed_week1.json"), encoding="utf-8"))
    for p in data["problems"]:
        conn.execute("INSERT INTO problems (frase, fuente, frecuencia, encaje) VALUES (?,?,?,?)",
                     (p["frase"], p["fuente"], p["frecuencia"], p["encaje"]))
    for c in data["content_pieces"]:
        # validate gancho
        v = validate_text(c["gancho"])
        if not v["ok"]:
            print("RECHAZADO dia", c["dia"], v["violations"])
            continue
        conn.execute("INSERT INTO content_pieces (dia, angulo, gancho, palabra_clave, estado) VALUES (?,?,?,?,?)",
                     (c["dia"], c["angulo"], c["gancho"], c["palabra_clave"], "validado"))
    conn.commit()
    conn.close()
    print("Seed aplicado.")

def cmd_run_week(args):
    dry = args.dry_run
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT dia, angulo, gancho, palabra_clave, estado FROM content_pieces ORDER BY dia").fetchall()
    print("=== Calendario semana (dry_run=%s) ===" % dry)
    for r in rows:
        v = validate_text(r[2])
        print(f"Dia {r[0]} | {r[1]} | estado={r[4]} | validador={'OK' if v['ok'] else 'FAIL '+str(v['violations'])}")
        print("   gancho:", r[2])
        print("   palabra clave:", r[3])
    conn.close()

def cmd_validate(args):
    text = " ".join(args.text)
    print(validate_text(text))

def main():
    parser = argparse.ArgumentParser(prog="narevo")
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("init-db")
    sub.add_parser("seed")
    rw = sub.add_parser("run-week")
    rw.add_argument("--dry-run", action="store_true", default=True)
    v = sub.add_parser("validate")
    v.add_argument("text", nargs="+")
    p = sub.add_parser("panel")
    p.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.cmd == "init-db": cmd_init_db(args)
    elif args.cmd == "seed": cmd_seed(args)
    elif args.cmd == "run-week": cmd_run_week(args)
    elif args.cmd == "validate": cmd_validate(args)
    elif args.cmd == "panel":
        sys.path.insert(0, os.path.join(BASE, "panel"))
        import server
        server.run(args.port)
    else: parser.print_help()

if __name__ == "__main__":
    main()
