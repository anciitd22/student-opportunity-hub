import shutil
import sqlite3
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "instance" / "opportunities.db"
SCHEMA_PATH = ROOT / "data" / "db_schema.sql"
BACKUP_DIR = ROOT / "data" / "backups"


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    con = sqlite3.connect(DB_PATH)
    try:
        con.executescript(schema)
        con.commit()
    finally:
        con.close()
    print(f"Initialized {DB_PATH}")


def stats():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    try:
        tables = cur.execute(
            "select name from sqlite_master where type='table' and name not like 'sqlite_%' order by name"
        ).fetchall()
        print(f"Database: {DB_PATH}")
        for (table,) in tables:
            count = cur.execute(f"select count(*) from {table}").fetchone()[0]
            print(f"{table}: {count}")
    finally:
        con.close()


def backup():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    target = BACKUP_DIR / f"opportunities-backup-{DB_PATH.stat().st_mtime_ns}.db"
    shutil.copy2(DB_PATH, target)
    print(f"Backup written to {target}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/db_tools.py [init|stats|backup]")
        raise SystemExit(1)

    command = sys.argv[1].lower()
    if command == "init":
        init_db()
    elif command == "stats":
        stats()
    elif command == "backup":
        backup()
    else:
        print(f"Unknown command: {command}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
