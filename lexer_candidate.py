"""Candidate: mini lexer. Same tokens as lexer.py scan(), regex scan, no json round-trip."""

import re

_SPACE = frozenset(" \t\r\n")

_TOKEN = re.compile(r"[ \t\r\n]+|#[^\n]*|[A-Za-z_][A-Za-z_0-9]*|[0-9]+|.", re.S)

_KIND = {}
for _c in " \t\r\n":
    _KIND[_c] = "Whitespace"
_KIND["#"] = "Comment"
for _c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_":
    _KIND[_c] = "Name"
for _c in "0123456789":
    _KIND[_c] = "Number"


def scan(text):
    """Token rules shared with the checker oracle. Return (kind, value) pairs."""
    if not isinstance(text, str):
        raise TypeError("text must be str")
    out = []
    i = 0
    n = len(text)
    while i < n:
        char = text[i]
        if char in _SPACE:
            j = i + 1
            while j < n and text[j] in _SPACE:
                j += 1
            kind, value, i = "Whitespace", text[i:j], j
        elif char == "#":
            j = text.find("\n", i)
            if j < 0:
                j = n
            kind, value, i = "Comment", text[i:j], j
        elif char.isascii() and (char.isalpha() or char == "_"):
            j = i + 1
            while j < n and text[j].isascii() and (text[j].isalnum() or text[j] == "_"):
                j += 1
            kind, value, i = "Name", text[i:j], j
        elif char.isascii() and char.isdigit():
            j = i + 1
            while j < n and text[j].isascii() and text[j].isdigit():
                j += 1
            kind, value, i = "Number", text[i:j], j
        else:
            kind, value, i = "Punctuation", char, i + 1
        out.append((kind, value))
    return out


def lex(text):
    """Regex scan; tokens are returned directly, without the json round-trip."""
    if not isinstance(text, str):
        raise TypeError("text must be str")
    get = _KIND.get
    return [(get(v[0], "Punctuation"), v) for v in _TOKEN.findall(text)]
