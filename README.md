<div align="center">

<img src="assets/banner.png" alt="factory-toolkit: the Factory design language and Guild submitter, in one Droid install" width="100%" />

# factory-toolkit

A Factory Droid plugin that bundles the Factory design language and the Factory Guild submitter.

[![License](https://img.shields.io/github/license/nikships/factory-toolkit?style=for-the-badge)](https://github.com/nikships/factory-toolkit/blob/main/LICENSE)
[![Release](https://img.shields.io/github/v/release/nikships/factory-toolkit?style=for-the-badge)](https://github.com/nikships/factory-toolkit/releases)
[![Stars](https://img.shields.io/github/stars/nikships/factory-toolkit?style=for-the-badge)](https://github.com/nikships/factory-toolkit/stargazers)

</div>

## What is this?

One plugin, two skills. `factory-design` teaches Droid the Factory (Droid) look: tokens, official logos, and rules for any medium. `factory-guild-submit` logs a link (post, project, video, blog) to your [Factory Guild](https://factory.ai/guild) submissions page through a small bundled CLI.

The repo is both a plugin and its own marketplace, so it installs with two commands.

## Quick Start

```bash
droid plugin marketplace add nikships/factory-toolkit
droid plugin install factory-toolkit@factory-toolkit --scope user
```

Or run `/plugins` inside Droid, add `nikships/factory-toolkit` on the **Marketplaces** tab, and install from **Available**. Use `--scope project` to install for one repo instead of your user.

Then ask for something:

> Build a settings page that looks like Factory made it

> Add https://x.com/someone/status/123 as a contribution in my factory.ai/guild submissions

To update later:

```bash
droid plugin marketplace update factory-toolkit
```

## What's included

| Skill | Use it for | Needs |
|-------|------------|-------|
| [`factory-design`](skills/factory-design/SKILL.md) | Apps, sites, TUIs, slides, READMEs, diagrams, and image prompts in the Factory style. Ships verified tokens, official logos, and the Guild community guidelines. | Nothing |
| [`factory-guild-submit`](skills/factory-guild-submit/SKILL.md) | Drafting a title and description from a link, dry-running, then submitting it to the Guild. Supports multi-link groups, file attachments, and withdrawals. | Node 18+ and a one-time Guild sign-in |

The first time you submit, the skill walks Droid through signing in. On macOS and Linux it can import your `__Secure-guild_session` cookie from Chrome, Brave, Edge, Arc (macOS), or Chromium; anywhere else you paste it once. Details are in the [skill](skills/factory-guild-submit/SKILL.md#one-time-auth).

If you already installed either skill on its own (for example with `npx skills add`), remove that copy. A personal skill with the same name takes precedence over the plugin's, so you would keep running the old version.

## Project Structure

```
factory-toolkit/
├── .factory-plugin/
│   ├── marketplace.json        Marketplace catalog (one entry, source "./")
│   └── plugin.json             Plugin metadata
├── assets/
│   ├── banner-art.png          AI-generated art panel used in the banner
│   ├── banner.png              README banner
│   └── social-preview.png      GitHub social preview (1280x640)
├── scripts/
│   ├── banner.py               Composites the banners from the art, official lockup, and Geist type
│   └── sync-skills.sh          Pulls the latest skills from their source repos
├── skills/
│   ├── factory-design/         Design rules, tokens, logos, references
│   └── factory-guild-submit/   Skill instructions and scripts/guild.mjs
├── LICENSE
└── README.md
```

## Documentation

| Resource | Description |
|----------|-------------|
| [`skills/factory-design/SKILL.md`](skills/factory-design/SKILL.md) | The design rules, in priority order |
| [`skills/factory-design/tokens.json`](skills/factory-design/tokens.json) | Colors, type, radii, and motion values |
| [`skills/factory-design/references/applying.md`](skills/factory-design/references/applying.md) | Per-medium guide, image prompts, restyle checklist |
| [`skills/factory-design/references/brand-kit.md`](skills/factory-design/references/brand-kit.md) | Logo files and usage rules |
| [`skills/factory-guild-submit/SKILL.md`](skills/factory-guild-submit/SKILL.md) | Auth, submit workflow, contribution types, errors |
| [`skills/factory-guild-submit/scripts/guild.mjs`](skills/factory-guild-submit/scripts/guild.mjs) | The Guild CLI (`auth`, `submit`, `withdraw`) |
| [Droid plugin docs](https://docs.factory.com/harness/plugins) | How Droid plugins and marketplaces work |

## Keeping the skills in sync

The skills are copied from their source repos, [nikships/factory-design](https://github.com/nikships/factory-design) and [nikships/factory-guild-submit](https://github.com/nikships/factory-guild-submit). Change them there, then refresh this repo:

```bash
scripts/sync-skills.sh
```

To rebuild the banners after editing `scripts/banner.py` (add `--layout social` for the social preview) (fonts: Geist from the [`geist`](https://www.npmjs.com/package/geist) npm package, Geist Mono from any Geist Mono build):

```bash
uv run --with pillow python scripts/banner.py \
  --sans Geist-Medium.ttf --sans-regular Geist-Regular.ttf \
  --mono GeistMono-Medium.otf --mono-bold GeistMono-SemiBold.otf
```

## Contributing

Issues and pull requests are welcome. Skill changes belong in the source repos above, so they reach both standalone and plugin users.

<a href="https://github.com/nikships/factory-toolkit/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=nikships/factory-toolkit" />
</a>

## License

MIT. See [LICENSE](LICENSE).

Unofficial and not endorsed by Factory. The Factory name, logos, and brand assets belong to Factory and are used under its [published logo rules](skills/factory-design/references/brand-kit.md#logo-rules). The Guild submitter calls undocumented Guild endpoints that may change without notice.

---

<div align="center">

[![Star History Chart](https://api.star-history.com/svg?repos=nikships/factory-toolkit&type=Date)](https://star-history.com/#nikships/factory-toolkit&Date)

</div>
