# gxstorer.github.io

Source for Grant X. Storer's personal website, built with [Quarto](https://quarto.org)
and hosted on GitHub Pages (same setup as Stephen Pitts' spittssj.github.io).

## Layout

| File | Page |
|---|---|
| `index.qmd` | Home / about (profile photo + bio + recent papers) |
| `research.qmd` | Papers, working papers, fieldwork |
| `projects.qmd` | Personal finance, macro, health data, philosophy |
| `tutorials.qmd` | LaTeX, Stata, research design |
| `writing.qmd` | Blog archive (auto-lists everything in `blog/posts/`) |
| `scripts/migrate_wordpress.py` | One-time import of the old WordPress blog |
| `_github-profile/README.md` | Your GitHub profile README (separate repo, see step 5) |

Search the files for `TODO` to find the spots that need your input
(headshot, CV, email, LinkedIn, current role, abstracts).

## Setup, step by step

**1. Install tools.** [Quarto](https://quarto.org/docs/get-started/) and
[pandoc](https://pandoc.org/installing.html), then `pip install requests beautifulsoup4`.

**2. Create the repo.** On GitHub, create a public repo named exactly
`gxstorer.github.io`, and push this folder to it.

**3. Import the blog (before cancelling WordPress).**

```bash
python scripts/migrate_wordpress.py
```

This writes all 91 posts to `blog/posts/<slug>/` with images, removes the
spam links that were injected into several posts, and adds a redirect from each
old URL. Skim a few posts, especially the ones the script flags.

Also export a full backup from WordPress (*Tools → Export → All content*) and
keep the XML somewhere safe (Google Drive is good for that).

**4. Build and publish.**

```bash
quarto render        # outputs to docs/
git add . && git commit -m "Build site" && git push
```

On GitHub: *Settings → Pages → Build from branch → `main` / `/docs`*.
The site is now live at https://gxstorer.github.io.

**5. Profile README.** Create a second public repo named `gxstorer`
(same as your username), copy `_github-profile/README.md` into it,
and it shows at the top of github.com/gxstorer. Pin your best repos there too.

**6. Move the domain (last).** Once the site looks right:

1. Add a file named `CNAME` at the repo root containing `grantxstorer.com`, re-render, push.
2. At your domain registrar, point DNS to GitHub Pages
   (A records 185.199.108.153, .109.153, .110.153, .111.153 and a `www` CNAME to
   `gxstorer.github.io`). Check GitHub's current docs for these values.
3. In *Settings → Pages*, tick **Enforce HTTPS** once the certificate is issued.
4. Now cancel the WordPress hosting, but **keep paying for the domain name
   itself**. That's what keeps old links working.

Old links like `grantxstorer.com/de-la-gente/` will then land on the
migrated post automatically.
