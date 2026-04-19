# Progress Log

## 2026-04-19

### Website foundation

- Created Flask app structure
- Added homepage, detail pages, source listing, and admin pages
- Added custom styling and mobile-friendly layout

### Database

- Created SQLite-backed storage
- Added `sources` and `opportunities` tables
- Added standalone SQL schema
- Added database tools for init, stats, and backup

### Data and research

- Added India-first opportunity seed data
- Added official sources such as AICTE, NITI Aayog, MeitY, DRDO, ISRO, DST, MEA, NICSI, and NSP
- Added institute and international research opportunity records

### Automation and ingestion

- Added source fetching starter script
- Added PDF extraction starter script support
- Created a recurring automation to revisit sources

### Deployment prep

- Added Render deployment configuration
- Added notes about SQLite limitations for free public hosting
- Added `/health` endpoint
- Added `/api/opportunities` feed for future app usage
- Added deployment checklist

### App-style experience

- Added PWA manifest
- Added service worker
- Added installable app-style support
- Added mobile bottom navigation and app banner

### Learning docs

- Added overview, database guide, source research notes, roadmap, and deployment notes

## Current local status

- Database exists locally
- Documentation exists locally
- Local preview can be run with `run_local.ps1`

## Current public status

- No public deployment yet
- No public domain yet
