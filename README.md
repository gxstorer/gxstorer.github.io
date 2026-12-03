# grantxstorer.com

Source for my personal website. Every folder below is a page on the site,
and each page's words live in that folder's **`index.qmd`** file.
Edit the file, commit, and the site rebuilds and publishes itself in about
2 minutes. You can watch progress under the **Actions** tab.

## Where to edit what

| On the website | Edit this file | Its downloads go in |
|---|---|---|
| **Home** (hats, numbers, featured work, bio, "Now") | [`index.qmd`](index.qmd) | [`images/`](images) |
| **Research** | [`research/index.qmd`](research/index.qmd) | `research/files/` |
| **Teaching** | [`teaching/index.qmd`](teaching/index.qmd) | `teaching/files/` |
| **Apps & Sheets** (menu) | [`projects/index.qmd`](projects/index.qmd) | [`projects/files/`](projects/files) |
| **Spreadsheets** gallery (`/sheets`) | [`sheets/index.qmd`](sheets/index.qmd) | |
| **Writing** (books + blog) | [`writing/index.qmd`](writing/index.qmd) | [`writing/files/`](writing/files) |
| ↳ **Blog** (archive page) | [`writing/blog/index.qmd`](writing/blog/index.qmd) | |
| ↳ each old blog post | `writing/blog/posts/<post-name>/index.qmd` | same folder as the post |
| **Tutorials** (menu: tutorials, templates, finance) | [`resources/index.qmd`](resources/index.qmd) | [`resources/files/`](resources/files) |
| **Start a research project** (`/start-research`) | [`start-research/index.qmd`](start-research/index.qmd) | |
| **CV** | [`cv/index.qmd`](cv/index.qmd) | `cv/files/` |

```
gxstorer.github.io/
├── index.qmd               Home page
├── images/                 Profile photo
├── research/index.qmd
├── teaching/index.qmd
├── projects/
│   ├── index.qmd
│   └── files/
├── writing/
│   ├── index.qmd           Writing landing page
│   ├── files/              Book draft PDF
│   └── blog/
│       ├── index.qmd       Blog archive page
│       └── posts/          91 old posts
├── resources/
│   ├── index.qmd           Tutorials, templates, finance tools
│   └── files/              Portfolio PDFs
├── sheets/index.qmd        Spreadsheet gallery
├── start-research/index.qmd  Six-step research project guide
├── cv/index.qmd
│
├── _quarto.yml             Menu, footer, site title
├── _design/                Colors, fonts, layout (rarely touched)
├── _github-profile/        Text for my GitHub profile page
├── scripts/                One-time WordPress import script
└── .github/workflows/      The auto-publish robot (never needs editing)
```

## Common edits

**Change the words on a page.** Open its `index.qmd`, click the pencil icon on
GitHub (or edit in GitHub Desktop), change the text, and commit.

**Add or replace a PDF.** Upload it into that page's `files/` folder, then link
to it from the page as `[Read it (PDF)](files/my-file.pdf)`. To update a file
later, upload a new one with the *same name* and the link keeps working.
Use names without spaces.

**Add a page to the menu.** Create a new folder with an `index.qmd`, then add it
to the `navbar` list in `_quarto.yml`.

**Formatting cheat sheet**

| You type | You get |
|---|---|
| `**bold**` | **bold** |
| `*italic*` | *italic* |
| `[text](https://…)` | a link |
| `## Heading` | a section heading |
| `- item` | a bullet |
| a blank line | a new paragraph |

`[Draft 3.0]{.chip .draft}` makes a small colored label (`.live` is green,
`.draft` is orange, plain `.chip` is gray).

The cover of *The Value of Your Life* is made from the photo and words in
`_design/covers/value-of-your-life.html`. To change the title or subtitle on
it, edit that file and run `zsh _design/covers/render.sh` (needs Google Chrome);
it rewrites `writing/value-of-your-life/cover.jpg` and `cover-banner.jpg`.

Lines starting with `:::` are layout boxes (cards, entries). Leave them in
matching pairs and edit the text between them.

**Hidden placeholders.** Spots for things you haven't added yet are wrapped in
comment markers (`<!--` and `-->`) and start with the word `PLACEHOLDER`, so
they don't show on the site. To publish one, delete the two markers and replace
the capitalized text and `PASTE-...-LINK` with the real details.

## If something goes wrong

If the site doesn't update, open the **Actions** tab. A red ✗ means the build
failed. Click it to see which file and line caused the problem, which is usually a
missing `:::`. Fix it and commit again. The live site keeps the last
good version until then.

Built with [Quarto](https://quarto.org) and hosted on GitHub Pages.
