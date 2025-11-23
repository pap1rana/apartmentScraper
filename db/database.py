import sqlite3
from datetime import datetime
from typing import List, Dict, Any


class Database:
    """
    Simple SQLite wrapper for storing apartment listings.

    Table: listings
        - id            INTEGER PRIMARY KEY AUTOINCREMENT
        - source        TEXT       (e.g. "halooglasi")
        - external_id   TEXT       (ID from remote site, e.g. 5425646356773)
        - title         TEXT
        - url           TEXT
        - price         TEXT       (raw text, e.g. '650 €')
        - location      TEXT
        - first_seen_at TEXT (ISO timestamp)

    Unique constraint on (source, external_id) so we can easily detect new ads.
    """

    def __init__(self, db_path: str = "data.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        
        self._create_schema()

    def _create_schema(self):
        cur = self.conn.cursor()

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS listings (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                source        TEXT NOT NULL,
                external_id   TEXT NOT NULL,
                title         TEXT,
                url           TEXT,
                price         TEXT,
                location      TEXT,
                first_seen_at TEXT NOT NULL
            )
            """
        )

        # Unique index to avoid duplicates
        cur.execute(
            """
            CREATE UNIQUE INDEX IF NOT EXISTS idx_listings_source_external
            ON listings(source, external_id)
            """
        )

        self.conn.commit()

    def insert_new_listings(self, listings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Insert listings into the database.

        Returns a list of *new* listings (those that were not already in DB).
        """
        if not listings:
            return []

        cur = self.conn.cursor()
        new_listings = []
        now = datetime.now().isoformat(timespec="seconds")

        for item in listings:
            try:
                cur.execute(
                    """
                    INSERT OR IGNORE INTO listings (
                        source, external_id, title, url, price, location, first_seen_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        item.get("source"),
                        item.get("external_id"),
                        item.get("title"),
                        item.get("url"),
                        item.get("price"),
                        item.get("location"),
                        now,
                    ),
                )

                # If rowcount is 1, it was actually inserted -> it's new
                if cur.rowcount == 1:
                    new_listings.append(item)
                    print(
                        f"[NEW LISTING] {item.get('title')} | "
                        f"{item.get('price')} | "
                        f"{item.get('location')} | "
                        f"{item.get('url')}"
                        f"\n"
                    )

            except sqlite3.Error as e:
                # We do not crash on a single bad record; just skip & continue.
                print(f"[DB ERROR] {e} for listing {item}")

        self.conn.commit()
        return new_listings

    def close(self):
        self.conn.close()


    def print_all_listings(self):
        """
        Utility method to print all listings in the database (for debugging).
        """
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM listings")
        rows = cur.fetchall()

        for row in rows:
            print(dict(row))
            print('\n')  
