"""Local SQLite backup and verification CLI. Never overwrites a backup."""
import argparse
from contextlib import closing
import os
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4

def verify(path):
    with closing(sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        return db.execute("PRAGMA integrity_check").fetchall() == [("ok",)]

def backup(source, directory):
    source = Path(source).resolve()
    directory = Path(directory).resolve()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / ("studio-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:8] + ".sqlite3")
    temp = target.with_suffix(".tmp")
    try:
        with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True)) as src:
            with closing(sqlite3.connect(temp)) as dst:
                src.backup(dst)
                dst.commit()
        if not verify(temp):
            raise RuntimeError("Backup integrity check failed")
        temp.replace(target)
        return target
    finally:
        temp.unlink(missing_ok=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=os.getenv("ZIGANORYX_DB", "data/studio.sqlite3"))
    parser.add_argument("--directory", default="data/backups")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.verify:
        ok = verify(args.source)
        print("OK" if ok else "FAILED")
        raise SystemExit(0 if ok else 1)
    print(backup(args.source, args.directory))
