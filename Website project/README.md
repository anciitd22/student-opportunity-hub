# Student Opportunity Hub

A Python + SQLite website for collecting internships, scholarships, fellowships, and research programs for students, with an India-first focus and room for automation.

## What is included

- Public opportunity listing page with search and filters
- Detail pages with source links, apply links, and optional PDF metadata
- Admin login and edit form for manual updates
- SQLite database stored in `instance/opportunities.db`
- SQL schema in `data/db_schema.sql`
- Database helper script in `scripts/db_tools.py`
- Seed dataset covering government, research-institute, and international programs
- Fetch script scaffold for source scraping and PDF text extraction

## Quick start

```powershell
.venv\Scripts\python.exe scripts\db_tools.py init
.venv\Scripts\python.exe scripts\seed_data.py
.venv\Scripts\python.exe app.py
```

Open `http://127.0.0.1:5000`.

## Important setup

1. Copy `.env.example` values into your shell or deployment platform settings.
2. Change `SECRET_KEY`.
3. Change `ADMIN_PASSWORD`.
4. Update the records in `data/opportunities.json` or use the admin UI.

## Project layout

- `app/`: Flask app, routes, templates, styling
- `data/`: source catalog and seed opportunity data
- `data/db_schema.sql`: standalone SQLite schema
- `docs/`: project notes, research log, database guide, and deployment learning docs
- `scripts/seed_data.py`: loads source and opportunity seed data into SQLite
- `scripts/db_tools.py`: initialize, inspect, or back up the database
- `scripts/fetch_sources.py`: starter fetcher for HTML pages and PDFs

## Learning documents

If you want to understand the project while reading it locally, start here:

- `docs/PROJECT_OVERVIEW.md`
- `docs/DATABASE_GUIDE.md`
- `docs/SOURCES_RESEARCH.md`
- `docs/DEPLOYMENT_NOTES.md`
- `docs/DEPLOY_CHECKLIST.md`
- `docs/ROADMAP.md`
- `docs/PROGRESS_LOG.md`
- `docs/ANDROID_APP_NOTES.md`

## Quick local preview

Easiest way to run the site locally:

```powershell
.\run_local.ps1
```

Then open:

`http://127.0.0.1:5000`

## Database commands

```powershell
.venv\Scripts\python.exe scripts\db_tools.py init
.venv\Scripts\python.exe scripts\db_tools.py stats
.venv\Scripts\python.exe scripts\db_tools.py backup
```

## Notes on automation

- The current fetch script is a starter pipeline, not a full production scraper.
- Many official sites change structure or expose PDF-only notices, so the safest long-term workflow is:
  1. fetch source page
  2. detect PDF notices
  3. extract summary text
  4. review important fields before publishing

## Deployment ideas

- Render or Railway for a simple free-ish Python deployment
- PythonAnywhere for a lightweight student/admin setup
- Cloudflare can be used later with a custom domain if you buy one

## Recommended public preview path

For this project, the best quick public preview path is Render:

- The app can run as a free Python web service
- You automatically get a public `onrender.com` URL after deploy
- Render supports Flask with `gunicorn`

This repo already includes [render.yaml](./render.yaml), so Render can detect the service settings automatically.

### Render deploy steps

1. Create an empty GitHub repo and push this project there.
2. Sign in to Render and create a new Blueprint or Web Service from that repo.
3. Let Render use the settings from `render.yaml`.
4. After the first deploy, you will get a public `*.onrender.com` website link.

## Android app path

The project now also includes a starter Android app in:

- `android/`

Read:

- `docs/ANDROID_APP_NOTES.md`

Important:

- The Android project is ready
- The APK has not been built yet in this environment
- Build should happen after the website has a real public URL

### Important database note

The current app uses SQLite in `instance/opportunities.db`.

- This is perfect for local development.
- On Render, the default filesystem is ephemeral, so SQLite data can be lost on restart or redeploy unless you attach persistent storage.
- Render's persistent disks are for paid services, not the basic free preview workflow.

So the practical setup is:

- Use the current SQLite database locally
- Use Render free for a public preview/demo link
- Upgrade later to a persistent database if you want reliable long-term editing online

### Why I am not using PythonAnywhere free as the main recommendation

PythonAnywhere free hosting is attractive for small Flask apps, but free accounts have outbound internet restrictions based on an allowlist. Since this project needs to fetch and track many external opportunity sites, that is a poor fit for the automation side of the project.

## Current source references checked on 2026-04-19

- NITI Aayog internship page
- Digital India Internship Portal schedule page
- ISRO internship and student project trainee page
- DRDO internship scheme page
- DST INSPIRE page
- Science Academies fellowship page
- CERN Summer Studentship page
- Mitacs Globalink page
- UTRIP page
- NUS SoC summer research internship page
