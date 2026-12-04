from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def data_directory() -> Path:
    """Return the configured private data directory (never derived from request data)."""
    return Path(os.environ.get("ARABIC_MUSIC_DATA_DIR", ".arabic-music-data")).expanduser().resolve()


class ProjectStore:
    """Small local-development store; not a multi-user/production database."""

    def __init__(self, root: Path | None = None) -> None:
        self.root = (root or data_directory()).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.audio_root = self.root / "audio"
        self.audio_root.mkdir(mode=0o700, exist_ok=True)
        self.database_path = self.root / "arabic_music.sqlite3"
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript("""
                CREATE TABLE IF NOT EXISTS projects (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL CHECK(length(name) BETWEEN 1 AND 120),
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS audio_assets (
                    id TEXT PRIMARY KEY,
                    project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    original_name TEXT NOT NULL,
                    storage_name TEXT NOT NULL UNIQUE,
                    content_type TEXT NOT NULL,
                    size_bytes INTEGER NOT NULL CHECK(size_bytes > 0),
                    sha256 TEXT NOT NULL,
                    analysis_json TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS ix_audio_assets_project_id ON audio_assets(project_id);
            """)

    @staticmethod
    def _project_dict(row: sqlite3.Row) -> dict[str, Any]:
        return {"id": row["id"], "name": row["name"], "created_at": row["created_at"]}

    def create_project(self, project_id: str, name: str) -> dict[str, Any]:
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO projects(id, name, created_at) VALUES (?, ?, ?)",
                (project_id, name, created_at),
            )
        return {"id": project_id, "name": name, "created_at": created_at}

    def list_projects(self) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute("SELECT id, name, created_at FROM projects ORDER BY created_at DESC").fetchall()
        return [self._project_dict(row) for row in rows]

    def get_project(self, project_id: str) -> dict[str, Any] | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT id, name, created_at FROM projects WHERE id = ?", (project_id,)
            ).fetchone()
        return self._project_dict(row) if row else None

    def register_audio_asset(
        self, *, asset_id: str, project_id: str, original_name: str, storage_name: str,
        content_type: str, size_bytes: int, sha256: str, analysis_json: str,
    ) -> dict[str, Any]:
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connect() as connection:
            connection.execute(
                """INSERT INTO audio_assets
                   (id, project_id, original_name, storage_name, content_type, size_bytes, sha256, analysis_json, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (asset_id, project_id, original_name, storage_name, content_type, size_bytes, sha256, analysis_json, created_at),
            )
        return {
            "id": asset_id, "project_id": project_id, "original_name": original_name,
            "size_bytes": size_bytes, "sha256": sha256, "created_at": created_at,
        }

    def get_audio_asset(self, project_id: str, asset_id: str) -> dict[str, Any] | None:
        import json

        with self._connect() as connection:
            row = connection.execute(
                """SELECT id, project_id, original_name, storage_name, content_type, size_bytes,
                          sha256, analysis_json, created_at
                   FROM audio_assets WHERE project_id = ? AND id = ?""",
                (project_id, asset_id),
            ).fetchone()
        if row is None:
            return None
        return {
            "id": row["id"], "project_id": row["project_id"],
            "original_name": row["original_name"], "storage_name": row["storage_name"],
            "content_type": row["content_type"], "size_bytes": row["size_bytes"],
            "sha256": row["sha256"], "analysis": json.loads(row["analysis_json"]),
            "created_at": row["created_at"],
        }

    def list_audio_assets(self, project_id: str) -> list[dict[str, Any]]:
        import json

        with self._connect() as connection:
            rows = connection.execute(
                """SELECT id, project_id, original_name, size_bytes, sha256, analysis_json, created_at
                   FROM audio_assets WHERE project_id = ? ORDER BY created_at DESC""",
                (project_id,),
            ).fetchall()
        return [
            {"id": row["id"], "project_id": row["project_id"], "original_name": row["original_name"],
             "size_bytes": row["size_bytes"], "sha256": row["sha256"],
             "analysis": json.loads(row["analysis_json"]), "created_at": row["created_at"]}
            for row in rows
        ]
