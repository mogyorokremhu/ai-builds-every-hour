"""Stop-word stripping: drop articles and filler so 'take the brass lamp' -> take brass lamp."""
from __future__ import annotations

from .tokenizer import Token

ARTICLES = frozenset({"a", "an", "the", "some", "my", "your"})
FILLER = frozenset({"please", "kindly", "then", "just", "now", "to", "at", "with", "of"})
# Words that look like filler but carry meaning for some verbs; never stripped.
PROTECTED = frozenset({"in", "on", "into", "onto", "from", "under", "with", "about"})


def strip_stopwords(tokens: list[Token], keep_prepositions: bool = True) -> list[Token]:
    """Remove articles and polite filler. Quoted tokens are never touched.

    'with' is kept when keep_prepositions is true (needed for 'unlock door with key');
    other filler such as 'at' ('look at lamp') and 'to' is dropped.
    """
    out: list[Token] = []
    for t in tokens:
        if t.quoted:
            out.append(t)
            continue
        w = t.text
        if w in ARTICLES:
            continue
        if w in PROTECTED and keep_prepositions:
            out.append(t)
            continue
        if w in FILLER:
            continue
        out.append(t)
    return out
