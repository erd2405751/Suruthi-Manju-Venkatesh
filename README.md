# Student Personal Brand & University Application Portfolio

A refined, editorial Python/Flask portfolio designed to read like both a personal brand website and a thoughtful university application dossier.

## Highlights
- **Single-source customization:** Edit one `PROFILE` dictionary in `app.py` to update every page automatically.
- **Editorial Dark & Archival Light Themes:** Persistent theme toggle with warm obsidian/champagne-gold dark mode and archival paper light mode.
- **Filterable Selected Work & Deep-Dive Case Studies:** Dedicated `/projects/<slug>` pages detailing problem, approach, outcomes, and reflections.
- **Writing & Reflections:** Dedicated `/writing/<slug>` reader pages for essays demonstrating curiosity and voice.
- **Leadership, Academics & Honors:** Structured timeline, coursework, and recognition table.
- **Printable Academic CV / Resume:** Clean `/resume` route styled with `@media print` for one-click **Print / Save as PDF**.
- **Validated Contact Workflow:** `POST /contact` validates fields, logs to terminal, appends to `data/messages.txt`, and renders confirmation alerts using Post/Redirect/Get.
- **JSON API:** Read-only `/api/portfolio` endpoint exposing structured portfolio metadata.

## Project Structure
```text
├── app.py                     # Flask backend, routes, and centralized PROFILE data
├── requirements.txt           # Python dependencies
├── data/                      # Auto-created folder storing contact form messages.txt
├── static/
│   ├── style.css              # Editorial dark/light design system + print stylesheet
│   ├── script.js              # Theme toggle, scroll reveals, filters, copy email
│   └── images/                # Local offline-ready SVG visuals
├── templates/
│   ├── base.html              # Shared layout, sticky navbar, mobile drawer, footer
│   ├── index.html             # Flagship portfolio homepage
│   ├── project_detail.html    # Project case study page
│   ├── essay_detail.html      # Essay / reflection reader page
│   ├── resume.html            # Print-ready Academic CV page
│   └── 404.html               # Branded 404 page
└── tests/
    └── test_app.py            # Automated route & contact form test suite
```

## Run Locally (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Then open **http://127.0.0.1:5000**.

## Run Automated Tests
```powershell
python -m unittest discover -s tests -v
```

## Customization Checklist
1. Open `app.py` and replace placeholders in `PROFILE`: `[Your Name]`, `monogram`, `[Your School Name]`, `[Your City, Country]`, email, GitHub, LinkedIn, GPA, honors, and project links.
2. Replace `static/images/portrait-placeholder.svg` with your real portrait photo (e.g. `static/images/portrait.jpg`) and update `portrait_image` in `app.py`.
3. Swap the sample projects, leadership roles, and essays with your own stories.
