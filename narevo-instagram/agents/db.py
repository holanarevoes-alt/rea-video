import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "narevo.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS problems (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  frase TEXT NOT NULL,
  fuente TEXT,
  frecuencia INTEGER DEFAULT 1,
  encaje TEXT CHECK(encaje IN ('Si','Parcial','No')) DEFAULT 'Si',
  created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS viral_reels (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  url TEXT,
  busqueda TEXT,
  visitas INTEGER,
  seguidores INTEGER,
  compartidos INTEGER,
  megusta INTEGER,
  duracion_s REAL,
  ratio_visitas_seguidores REAL,
  ratio_compartidos_megusta REAL,
  gancho TEXT,
  estructura TEXT,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS formulas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT,
  descripcion TEXT,
  ejemplo TEXT,
  por_que_funciona TEXT,
  semana TEXT
);
CREATE TABLE IF NOT EXISTS content_pieces (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  dia INTEGER,
  angulo TEXT,
  problema_id INTEGER,
  formula_id INTEGER,
  gancho TEXT,
  guion TEXT,
  texto_publicacion TEXT,
  hashtags TEXT,
  palabra_clave TEXT,
  estado TEXT DEFAULT 'borrador',
  version TEXT DEFAULT 'A',
  created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS results (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  content_piece_id INTEGER,
  alcance INTEGER,
  visualizaciones INTEGER,
  guardados INTEGER,
  compartidos INTEGER,
  clics_enlace INTEGER,
  ventas INTEGER,
  fecha TEXT
);
CREATE TABLE IF NOT EXISTS comments_handled (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  comment_id TEXT,
  keyword TEXT,
  replied INTEGER DEFAULT 0,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS provider_quota (
  provider TEXT PRIMARY KEY,
  tipo TEXT,
  credits_remaining REAL,
  next_renewal TEXT,
  last_check TEXT
);
"""

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    conn.commit()
    conn.close()
    return DB_PATH

if __name__ == "__main__":
    print(init_db())
