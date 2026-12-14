# Lasan Perera — Portfolio

My personal portfolio website. Live at **[lasan-perera.github.io](https://lasan-perera.github.io)**.

Electronic & Telecommunication Engineering undergraduate at the University of Moratuwa,
building robots, embedded systems and custom hardware.

## About

A single-page portfolio covering my experience, projects, and competition results — from
competition micromice to medical IoT devices. Built with plain HTML, CSS and JavaScript,
no frameworks. Features a light/dark theme toggle and a responsive layout.

## Human and AI-agent versions

Visitors are first asked whether they are a human or an AI agent:

- **Human** shows the normal site (`index.html`). The choice is remembered for the browser
  session; a link with `?view=human` skips the question.
- **AI agent** goes to `agent/index.html`, a plain text-only page with the same content.

The text version lives in [`llms.txt`](llms.txt) (also served as-is for AI crawlers).
`agent/index.html` is generated from it, so after changing projects, experience or awards:

1. Update `llms.txt` to match.
2. Run `python3 tools/build_agent_page.py` to rebuild the agent page.

## Built with

- HTML5
- CSS3 (custom properties for theming)
- Vanilla JavaScript
- Hosted on GitHub Pages

## Run it locally

Clone the repo and open `index.html` in any browser — no build step needed.

```bash
git clone https://github.com/Lasan-Perera/Lasan-Perera.github.io.git
```

## Credit

Design based on [portfolio-html](https://github.com/CommunityPro/portfolio-html) by
CommunityPro, used under the MIT License.

## License

[MIT](LICENSE)
