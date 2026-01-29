# Movies Explorer (static)

Simple static frontend that reads `IMDB-Movie-Data.csv` (client-side) and shows a filterable top-N table.

How to deploy on GitHub Pages (no installations):

1. Create a new GitHub repository and push this project root to it (include `IMDB-Movie-Data.csv`).
2. In GitHub: go to Repository Settings → Pages.
3. Under "Source" select the branch (e.g., `main`) and folder `root (/)`, then click Save.
4. Wait a minute — your site will be available at `https://<your-username>.github.io/<repo-name>/` and will load `index.html`.

Notes:
- Ensure `IMDB-Movie-Data.csv` is in the repository root so `index.html` can fetch it.
- No backend or installations needed; the page uses PapaParse from a CDN to parse CSV in-browser.

If you want, I can also update the repository to include a small sample JSON instead of the full CSV.
