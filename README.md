# Arianna Laudazzi’s portfolio

The site publishes to [alaudazzi.com](https://alaudazzi.com/) with GitHub Pages. The `content` folder holds the text that appears on the site.

## Suggest a copy edit

1. Open the relevant file in GitHub. Choose `content/about.md` for the introduction and How I work, `content/timeline.md` for timeline descriptions, `content/writing-samples.md` for writing links, or a page in `content/case-studies`.
2. Select the pencil icon and edit the copy. Keep the section headings and writing link format. Separate paragraphs with a blank line.
3. Select **Commit changes**, choose the option to propose the edit on a new branch, and open a pull request. If GitHub offers **Fork this repository**, use it to propose the edit from your copy.
4. The site owner reviews the changes. Once merged into `main`, GitHub Actions publishes the site.

## Local preview

Run `python3 build.py` with Python 3.9 or later, then serve the output with `python3 -m http.server 4173 --directory dist`. Open [the local preview](http://127.0.0.1:4173/). GitHub Pages runs the same build.

Site styles and artwork live in `assets`. The publishing workflow uses the GitHub Pages base path for previews and uses the custom domain when configured.
