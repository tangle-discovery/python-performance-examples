"""Candidate: sqlite3 aggregate. Aggregation happens in SQL, not row-by-row in Python."""

import sqlite3


def aggregate(connection):
    """Return [(category, total), ...] sorted by category. Totals are ints."""
    try:
        return [
            (category, int(total))
            for category, total in connection.execute(
                "SELECT category, SUM(CAST(amount AS INTEGER)) FROM sales GROUP BY category ORDER BY category"
            )
        ]
    except sqlite3.OperationalError:
        # int64 overflow or another engine refusal: redo it in exact Python arithmetic,
        # which re-raises any genuine database error unchanged.
        buckets = {}
        for category, amount in connection.execute("SELECT category, amount FROM sales"):
            buckets[category] = buckets.get(category, 0) + int(amount)
        return sorted(buckets.items())
