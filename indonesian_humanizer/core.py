"""Deterministic editing for a small set of redundant phrases."""
import re

_RULES = (
    (r"\bdalam rangka untuk\b", "untuk"),
    (r"\bpada saat\b", "saat"),
    (r"\badalah merupakan\b", "merupakan"),
    (r"\bagar supaya\b", "agar"),
    (r"\bhal ini disebabkan karena\b", "hal ini terjadi karena"),
    (r"\bmelakukan upaya untuk\b", "berupaya untuk"),
    (r"\bdapat memungkinkan\b", "memungkinkan"),
    (r"\badapun mengenai\b", "mengenai"),
)
_PROTECTED = re.compile(r'''```[\s\S]*?```|`[^`\n]*`|https?://[^\s<>]+|\[[^\]\n]*\]\(https?://[^)]+\)|"[^"\n]*"''')

def _rewrite(text, edits):
    for pattern, replacement in _RULES:
        def substitute(match):
            result = replacement.capitalize() if match.group(0)[0].isupper() else replacement
            edits.append({"before": match.group(0), "after": result})
            return result
        text = re.sub(pattern, substitute, text, flags=re.IGNORECASE)
    return text

def humanize(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    edits = []
    pieces = []
    start = 0
    for match in _PROTECTED.finditer(text):
        pieces.append(_rewrite(text[start:match.start()], edits))
        pieces.append(match.group(0))
        start = match.end()
    pieces.append(_rewrite(text[start:], edits))
    return "".join(pieces), edits
