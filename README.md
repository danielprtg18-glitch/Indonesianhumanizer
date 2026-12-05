# Indonesian Humanizer

A conservative, offline Indonesian writing editor and reusable AI writing guide.
It reduces redundant wording without sending text to external services.

## Quick start

Python 3.10+; no runtime dependencies. From the repository root:

```sh
python -m indonesian_humanizer examples/input.txt --report
python -m unittest discover -s tests -v
```

Optional installation: `python -m pip install .`.
Then use `indonesian-humanizer input.txt --report`.

Python API:

```python
from indonesian_humanizer import humanize
text, edits = humanize("Dalam rangka untuk meningkatkan kualitas layanan.")
print(text)
# Untuk meningkatkan kualitas layanan.
```

The CLI writes revised text to stdout and an optional JSON summary to stderr.
It never modifies the input file. Review edits before relying on them.
For deeper stylistic revision, provide the instructions in 
[skill/SKILL.md](skill/SKILL.md) to a compatible AI assistant; the CLI itself
does not use an LLM. AI hosting and installation depend on the chosen assistant.

## Limitations

This first preview uses eight phrase rules, not a grammar parser.
It preserves common quoted spans, inline/fenced code, URLs and Markdown links,
but is not a comprehensive Markdown or legal-document parser.
It may miss context or change nuances. Human review is required for official
documents. It does not detect AI authorship or guarantee any detector outcome.
No real audit or personal data is included.

[Dokumentasi Bahasa Indonesia](README.id.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

MIT license (proposed for publication by the project owner).
