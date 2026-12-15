# vaf-blog

The lab notebook of [Visual Agent Forge](https://github.com/apfelmaennchen/VisualAgentForge),
built with [Hugo](https://gohugo.io/) and published on GitHub Pages (`.github/workflows/pages.yml`,
on every push to `main`). The layout is the repository's own (`layouts/`, `static/css/`), no theme.

- A post is a folder `content/posts/<slug>/` with `index.md` and its images next to it.
- `draft: true` in a post's front matter keeps it off the site.
- Preview: `hugo server --buildDrafts`, then http://localhost:1313/.
- Comments: giscus in the Discussions of the VAF repository; the ids go into `hugo.toml`
  under `[params.giscus]` (from https://giscus.app). Without them no comments are shown.
