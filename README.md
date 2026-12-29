# KRIVEN — downloads

The public shop window for everything I build: one page, every download, no
installer and no account. Live at **https://nk12kumar.github.io/kriven/**.

## How this repo works

`index.html` is generated, not hand-written. The product list, copy and links
live in `tools/gen_site.py`; the hero image is composited by `tools/hero.py`
from real screenshots.

    python tools/gen_site.py     # rebuild index.html after editing PRODUCTS
    python tools/hero.py         # rebuild assets/hero.png

Then commit and push — GitHub Pages serves the branch root.

## Why a separate page

A GitHub profile is a code host, not a shop. This page is the link I can send to
a recruiter, a small business owner or a friend: everything in one place, with
direct download buttons instead of release pages.

Assets in `assets/` come from the repository `nk12Kumar/nk12Kumar` (the mark,
the small mark) plus the screenshots in the projects themselves.
