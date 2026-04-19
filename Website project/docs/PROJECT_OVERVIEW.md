# Project Overview

## Goal

This project is a student opportunity website focused mainly on Indian students. The idea is to collect internships, scholarships, fellowships, summer research programs, and other useful academic opportunities in one place.

The website is designed to help students:

- discover good opportunities quickly
- see important details without reading every source page from scratch
- find the official application link
- view PDF-linked notices when opportunities are published as documents
- browse opportunities by field, type, and status

## What the website currently does

- Shows a public homepage with opportunity cards
- Shows detail pages for each opportunity
- Stores opportunities in a SQLite database
- Lets you manage entries from an admin section
- Stores source websites separately from opportunity records
- Supports PDF-related fields in the database
- Includes starter automation scripts for fetching source content and PDF text
- Includes app-style PWA support so the site can be installed to a phone home screen

## Current tech stack

- Backend: Flask
- Database: SQLite
- Styling: custom CSS
- Data seeding: JSON source files + Python scripts
- PDF extraction: `pypdf`
- Source fetching: `requests` + `beautifulsoup4`
- App-style support: web manifest + service worker

## Main folders

- `app/`: Flask application code
- `app/templates/`: HTML templates
- `app/static/css/`: styling
- `data/`: seed data, schema, fetched results
- `scripts/`: helper scripts for seeding, database tools, and fetching
- `docs/`: learning notes and project documents
- `instance/`: SQLite database file

## Main learning idea

This project is not only a website. It is also a practical full-stack learning project.

By reading the files, you can learn:

- how a Flask app is structured
- how a database is connected to a Python app
- how seed data is loaded
- how scraping and PDF extraction can be added
- how deployment preparation works

## Current limitations

- The public app is not deployed online yet
- The local preview must be run manually
- The scraper is still a starter version, not a full robust production system
- SQLite is good for local development, but not the best long-term online database for a public site with frequent updates

## Next useful improvements

- Add more Indian government scholarship schemes
- Add scrape logs and update history
- Add deadline reminders and “closing soon” badges
- Add better filters for class level, stream, and state
- Add pagination
- Add richer PDF processing
- Deploy to a public hosting platform
