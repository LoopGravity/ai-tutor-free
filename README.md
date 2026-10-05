# Sapient Edge — AI Deep Learning Atlas

**0→100 expert learning paths** for five roles:

1. **AI Architect**
2. **AI Engineer**
3. **AI Inference Engineer**
4. **AI Infrastructure**
5. **Agentic AI**

Plus a **Shared Core**, original explainers, Mermaid diagrams, quizzes, XP/progress tracking, and verified resource links (as of Oct 2026).

Built for working engineers leveling into deep AI systems work — not absolute beginners.

## Use it

Open `index.html` in a browser (works offline; Mermaid diagrams need network once, otherwise diagram source is shown).

Or serve locally:

```bash
python3 -m http.server 8080 --directory .
# open http://localhost:8080
```

Progress and XP save in `localStorage`.

## What's inside

| Path | Purpose |
|------|---------|
| `index.html` | App shell (inlined curriculum + concepts) |
| `assets/js/app.js` | UI logic |
| `data/curriculum.json` | Full curriculum |
| `data/concepts.json` | Deep concept cards + Mermaid |
| `docs/resources_linkcheck.csv` | Verified URL report |
| `docs/launch-post.md` | Blog launch draft |
| `docs/x-thread.md` | X thread draft |
| `scripts/` | Build helpers |

Each **subject** includes: why it matters, a 150–400 word original explainer, verified resources with URLs, a hands-on lab, topics/subtopics, and self-check questions.

## GitHub Pages

Workflow: `.github/workflows/pages.yml`. After you push to GitHub, enable Pages (GitHub Actions source). Site publishes from repo root.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

- **Code** (HTML/JS/CSS/scripts): [MIT](./LICENSE)
- **Content** (curriculum, explainers): [CC BY 4.0](./LICENSE-CONTENT)

Credit: **Sapient Edge**.

## Disclaimer

Learning atlas, not certification. Links verified Oct 2026; re-check before relying on them. Not legal advice for EU AI Act / compliance topics.
