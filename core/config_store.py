# core/config_store.py
import sqlite3
import threading
from typing import Any, Optional

_SCHEMA = """
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS guild_settings(
  guild_id INTEGER NOT NULL,
  key TEXT NOT NULL,
  value TEXT,
  PRIMARY KEY(guild_id, key)
);
CREATE TABLE IF NOT EXISTS modules(
  guild_id INTEGER NOT NULL,
  module TEXT NOT NULL,
  enabled INTEGER NOT NULL DEFAULT 1,
  PRIMARY KEY(guild_id, module)
);
CREATE TABLE IF NOT EXISTS custom_commands(
  guild_id INTEGER NOT NULL,
  name TEXT NOT NULL,
  reply TEXT NOT NULL,
  PRIMARY KEY(guild_id, name)
);
CREATE TABLE IF NOT EXISTS birthdays(
  guild_id INTEGER NOT NULL,
  user_id INTEGER NOT NULL,
  date TEXT NOT NULL,              -- ISO: YYYY-MM-DD
  PRIMARY KEY(guild_id, user_id)
);
CREATE TABLE IF NOT EXISTS mod_logs(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  guild_id INTEGER NOT NULL,
  action TEXT NOT NULL,
  actor_id INTEGER NOT NULL,
  target_id INTEGER,
  reason TEXT,
  created_at DATETIME DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
"""

class ConfigStore:
    """Stockage centralisé (SQLite) pour toutes les configs du bot, par serveur."""
    def __init__(self, path: str = "data/scorpio.db"):
        self.path = path
        self._lock = threading.RLock()
        self._ensure_db()

    def _connect(self):
        return sqlite3.connect(self.path, check_same_thread=False)

    def _ensure_db(self):
        with self._lock, self._connect() as con:
            con.executescript(_SCHEMA)

    # ---------- KV générique ----------
    def set(self, guild_id: int, key: str, value: str) -> None:
        with self._lock, self._connect() as con:
            con.execute(
                "INSERT INTO guild_settings(guild_id, key, value) VALUES(?,?,?) "
                "ON CONFLICT(guild_id,key) DO UPDATE SET value=excluded.value",
                (guild_id, key, value),
            )

    def get(self, guild_id: int, key: str) -> Optional[str]:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT value FROM guild_settings WHERE guild_id=? AND key=?", (guild_id, key))
            row = cur.fetchone()
            return row[0] if row else None

    def delete(self, guild_id: int, key: str) -> None:
        with self._lock, self._connect() as con:
            con.execute("DELETE FROM guild_settings WHERE guild_id=? AND key=?", (guild_id, key))

    # ---------- Modules on/off ----------
    def set_module(self, guild_id: int, module: str, enabled: bool) -> None:
        with self._lock, self._connect() as con:
            con.execute(
                "INSERT INTO modules(guild_id, module, enabled) VALUES(?,?,?) "
                "ON CONFLICT(guild_id,module) DO UPDATE SET enabled=excluded.enabled",
                (guild_id, module, 1 if enabled else 0),
            )

    def is_module_enabled(self, guild_id: int, module: str, default: bool = True) -> bool:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT enabled FROM modules WHERE guild_id=? AND module=?", (guild_id, module))
            row = cur.fetchone()
            return (row[0] == 1) if row else default

    def all_modules(self, guild_id: int) -> list[tuple[str, bool]]:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT module, enabled FROM modules WHERE guild_id=?", (guild_id,))
            return [(m, e == 1) for m, e in cur.fetchall()]

    # ---------- Custom commands ----------
    def set_custom_command(self, guild_id: int, name: str, reply: str) -> None:
        with self._lock, self._connect() as con:
            con.execute(
                "INSERT INTO custom_commands(guild_id,name,reply) VALUES(?,?,?) "
                "ON CONFLICT(guild_id,name) DO UPDATE SET reply=excluded.reply",
                (guild_id, name, reply),
            )

    def get_custom_command(self, guild_id: int, name: str) -> Optional[str]:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT reply FROM custom_commands WHERE guild_id=? AND name=?", (guild_id, name))
            row = cur.fetchone()
            return row[0] if row else None

    def delete_custom_command(self, guild_id: int, name: str) -> None:
        with self._lock, self._connect() as con:
            con.execute("DELETE FROM custom_commands WHERE guild_id=? AND name=?", (guild_id, name))

    def list_custom_commands(self, guild_id: int) -> list[tuple[str, str]]:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT name, reply FROM custom_commands WHERE guild_id=?", (guild_id,))
            return cur.fetchall()

    # ---------- Birthdays ----------
    def set_birthday(self, guild_id: int, user_id: int, date_iso: str) -> None:
        with self._lock, self._connect() as con:
            con.execute(
                "INSERT INTO birthdays(guild_id,user_id,date) VALUES(?,?,?) "
                "ON CONFLICT(guild_id,user_id) DO UPDATE SET date=excluded.date",
                (guild_id, user_id, date_iso),
            )

    def get_birthday(self, guild_id: int, user_id: int) -> Optional[str]:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT date FROM birthdays WHERE guild_id=? AND user_id=?", (guild_id, user_id))
            row = cur.fetchone()
            return row[0] if row else None

    def list_birthdays(self, guild_id: int) -> list[tuple[int, str]]:
        with self._lock, self._connect() as con:
            cur = con.execute("SELECT user_id, date FROM birthdays WHERE guild_id=?", (guild_id,))
            return cur.fetchall()

    # ---------- Mod logs ----------
    def add_mod_log(self, guild_id: int, action: str, actor_id: int, target_id: Optional[int], reason: Optional[str]) -> None:
        with self._lock, self._connect() as con:
            con.execute(
                "INSERT INTO mod_logs(guild_id, action, actor_id, target_id, reason) VALUES(?,?,?,?,?)",
                (guild_id, action, actor_id, target_id, reason),
            )

    def recent_mod_logs(self, guild_id: int, limit: int = 20) -> list[tuple[Any, ...]]:
        with self._lock, self._connect() as con:
            cur = con.execute(
                "SELECT id, action, actor_id, target_id, reason, created_at "
                "FROM mod_logs WHERE guild_id=? ORDER BY id DESC LIMIT ?",
                (guild_id, limit),
            )
            return cur.fetchall()
