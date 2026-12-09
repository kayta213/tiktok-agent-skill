# Contributing to tiktok-agent-skill

Contributions that keep this pack accurate, honest, and genuinely useful across English and Bahasa Indonesia are welcome.

## What helps most

- Add English or Bahasa Indonesia hook formulas in `skills/tt-video/hooks.json` (include `template`, `example`, `on_screen`, `best_for`, `trap`, and a tested `match` regex).
- Add TikTok-specific or Indonesian AI slop phrases in `skills/tt-human/slop.json`.
- Refine the 100-point profile audit in `skills/tt-profile/rubric.json` or caption rules in `skills/tt-caption/caption.py`.
- Keep platform limits grounded in current platform behavior. If a character limit or policy changed, cite the official source in your PR.
- Keep all CLI tools zero-dependency Python 3 standard library only, with UTF-8 stdout/stderr guards for Windows compatibility.
- Keep zero fabricated examples or engagement guarantees.

## Workflow

1. Fork this repository and create a topic branch from `main`.
2. Edit the skill markdown, JSON data, or Python script.
3. Run the automated verification suite locally before committing:

```bash
python -m compileall -q skills tests
python -m unittest discover -s tests -v
```

On Windows PowerShell:

```powershell
py -3 -m compileall -q skills tests
py -3 -m unittest discover -s tests -v
```

4. Open a pull request explaining what changed and what real test or platform change motivated it.

## License

By contributing, you agree that your contributions will be licensed under the repository's [MIT License](LICENSE).
