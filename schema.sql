-- Punegork D1 şeması.  Uygula: npx wrangler d1 execute punegork --remote --file=schema.sql
CREATE TABLE IF NOT EXISTS settings (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
INSERT OR IGNORE INTO settings (key, value) VALUES ('launch_open', '1'), ('price_launch_try', '230000'), ('price_standard_try', '300000');

-- Lansman serisi: 001–009. status: available | reserved | production | testing | delivered
CREATE TABLE IF NOT EXISTS units (
  no             INTEGER PRIMARY KEY,
  status         TEXT NOT NULL DEFAULT 'available',
  reservation_id INTEGER,
  note           TEXT,
  updated_at     TEXT NOT NULL DEFAULT (datetime('now'))
);
INSERT OR IGNORE INTO units (no) VALUES (1),(2),(3),(4),(5),(6),(7),(8),(9);

-- status: new | contacted | confirmed | cancelled
CREATE TABLE IF NOT EXISTS reservations (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  ref          TEXT UNIQUE,
  created_at   TEXT NOT NULL DEFAULT (datetime('now')),
  name         TEXT NOT NULL,
  email        TEXT NOT NULL,
  phone        TEXT NOT NULL,
  city         TEXT NOT NULL,
  contact_pref TEXT,
  usage        TEXT,
  config       TEXT,
  note         TEXT,
  lang         TEXT,
  status       TEXT NOT NULL DEFAULT 'new',
  unit_no      INTEGER,
  admin_note   TEXT,
  ip_hash      TEXT
);
CREATE INDEX IF NOT EXISTS idx_res_ip ON reservations(ip_hash, created_at);

-- status: new | answered | closed
CREATE TABLE IF NOT EXISTS messages (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  name       TEXT NOT NULL,
  email      TEXT NOT NULL,
  phone      TEXT,
  topic      TEXT,
  message    TEXT NOT NULL,
  lang       TEXT,
  status     TEXT NOT NULL DEFAULT 'new',
  ip_hash    TEXT
);
CREATE INDEX IF NOT EXISTS idx_msg_ip ON messages(ip_hash, created_at);

-- Sahipler ve dijital araç profili. stage: order | chassis | assembly | electrical | testing | ready | delivered
CREATE TABLE IF NOT EXISTS owners (
  id               INTEGER PRIMARY KEY AUTOINCREMENT,
  unit_no          INTEGER NOT NULL UNIQUE,
  reservation_id   INTEGER,
  name             TEXT NOT NULL,
  config           TEXT NOT NULL DEFAULT 'undecided',
  token            TEXT NOT NULL UNIQUE,
  stage            TEXT NOT NULL DEFAULT 'order',
  settings         TEXT NOT NULL DEFAULT '{}',
  community_opt_in INTEGER NOT NULL DEFAULT 0,
  created_at       TEXT NOT NULL DEFAULT (datetime('now'))
);

-- kind: production | service | setup | note
CREATE TABLE IF NOT EXISTS owner_events (
  id       INTEGER PRIMARY KEY AUTOINCREMENT,
  owner_id INTEGER NOT NULL REFERENCES owners(id) ON DELETE CASCADE,
  at       TEXT NOT NULL DEFAULT (date('now')),
  kind     TEXT NOT NULL,
  title    TEXT NOT NULL,
  detail   TEXT
);
CREATE INDEX IF NOT EXISTS idx_ev_owner ON owner_events(owner_id, at);
