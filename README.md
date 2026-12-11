# Beyond TCS, Infosys & HCL — Chennai, Part 02

Independent company discovery guide by productwithsasi. This is the approved static directory. It uses the Part 03 design, the previous Beyond TCS notice pattern, and the same profile photograph used by Genesyschennai (Git blob `43f186ca18bc7e70abfec6de50ad6b675c8acd13`). No company logos or current hiring claims.

## Local preview

Unzip the project, open a terminal in the folder and run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/ in a browser. The site also works by opening `index.html` directly in most browsers. No build, database, credentials or backend is needed for the static site.

## Update content

Edit `companies.json` (the canonical dataset, including source links and verification notes). Run `python3 build.py` to regenerate the published static `index.html`. The site does not need Python at runtime. `template.html` contains the reused layout; this is not the page to deploy as an entry point.

## Before publishing

- Once the final host is known, regenerate metadata with `SITE_URL=https://your-final-site.example python3 build.py`, replacing the example with the real HTTPS site URL. The published source uses https://sksasikumar0712-cell.github.io/Beyond-TCS-Infosys-HCL-parttwo/ as its GitHub Pages metadata base; update this if deploying elsewhere.
- Hexaware's main website and careers landing page returned a JavaScript anti-bot challenge. The employer-branded India Oracle board is readable, but the navigation from the official domain could not be confirmed. Manually check both before launch.
- Office locations are supported by current company pages, recruitment pages or legal listings; physical operation at every building cannot be independently guaranteed. DXC is specifically labelled as a registered office. No current hiring counts are asserted.
- Manually verify the LinkedIn short link and signed-in People search results. The HR URLs reproduce the working Chennai keyword pattern from Part 03, without currentCompany filters. No personal contact data is collected.
- GitHub Pages or Vercel Other preset: serve the project root; no build command needed. Deployment is separate from publishing source code.
