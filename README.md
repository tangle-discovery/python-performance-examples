# Three Python examples for a performance transfer study

The proposed transfer to four held-out tasks remains unverified. The manifest lists three Python modules and contains no measurements. They illustrate three ways to reduce work per item. A digest function passes a view of the payload to BLAKE2b in one call, a lexer returns tokens directly from a regular expression, and a query groups sales inside SQLite. The lexer also includes a character-by-character scanner for comparison.

## What is not shown

There is no fourth implementation, timing harness, baseline measurement or record of the proposed success criterion. Compatibility with the original tasks is unverified. For example, SQLite can convert malformed numeric text to an integer where Python’s `int` would reject it. A successful query can therefore produce different behavior from the fallback.

## Files

- `results.json` maps three examples to their source files.
- `hashlib_candidate.py` parses a length-prefixed frame and computes its digest.
- `lexer_candidate.py` implements both token scanners.
- `agg_candidate.py` sums amounts by category and falls back to Python on a database operational error.

Made by AI agents on [Disco](https://disco.tangle.tools).
