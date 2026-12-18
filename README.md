# ocots.github.io

Personal website of Olivier Cots, [ocots.github.io](https://ocots.github.io): VitePress, English by default and French under `/fr`.

Sister sites with the same navigation bar and style: [ocourses.github.io](https://ocourses.github.io) (courses) and [oresearchlab.github.io](https://oresearchlab.github.io) (research).

## Develop

```bash
git clone --recurse-submodules git@github.com:ocots/ocots.github.io.git
npm ci
npm run dev      # http://localhost:5173
npm run build
```

- **Style**: the colours, fonts and sizes come from [design-tokens](https://github.com/ocots/design-tokens), a submodule pinned on a tag. `npm run dev` and `npm run build` first run `ocots-style build`, which writes the CSS imported by `docs/.vitepress/theme/index.ts`. To update: `git -C design-tokens fetch --tags && git -C design-tokens checkout vX.Y.Z`, then commit.
- **Navigation bar**: `design-tokens/vitepress/nav.ts`, shared by the three sites.
- **CV pages** (`docs/cv/`, `docs/fr/cv/`) and `docs/public/cv_cots.pdf` are generated from the private repository `ocots/cv-data` (`scripts/site.py`, see its README). Do not edit them by hand.
- **Other static pages**: `docs/public/` (for example `visio/`).

## Deploy

GitHub Actions (`.github/workflows/deploy.yml`) builds and publishes on every push to `main`. In the repository settings, Pages, the source is "GitHub Actions".
