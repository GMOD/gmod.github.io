# gmod.org

The source of [gmod.org](https://gmod.org), built with [Hugo](https://gohugo.io).

```sh
hugo server                                # preview at http://localhost:1313
hugo && python3 scripts/check_links.py     # build, then check internal links
```

`mediawiki/images` is large and the build doesn't need it. To skip it:

```sh
git clone --filter=blob:none --no-checkout git@github.com:GMOD/gmod.github.io.git
cd gmod.github.io
git sparse-checkout set --no-cone '/*' '!/mediawiki/'
git checkout main
```

## Where things are

- `content/wiki/`: the pages. `content/wiki/Chado.md` is served at `/wiki/Chado/`
- `content/_index.md`: the three link columns on the home page
- `data/tools.yaml`: the tools shown on the home page and on GMOD Components
- `data/successors.yaml`: which old tools point readers at a newer one
- `layouts/`, `assets/css/site.css`: the design
- `mediawiki/images/`: images from the old wiki. Pages load them from
  `raw.githubusercontent.com/.../main/mediawiki/images`, so keep this folder

## Editing a page

Set `date` in the front matter when you update a page's content. A page dated
before 2020 shows a notice that it's kept for reference.

To remove or rename a page, add its old address to `aliases` on the page that
replaces it:

```yaml
aliases:
  - "/wiki/Old_Name"
```

A file name containing brackets, a comma or an apostrophe also needs `url` and
`outputs: [html]`, because Hugo drops those characters. See
`content/wiki/Tripal_Tutorial_(v1.0).md`.
