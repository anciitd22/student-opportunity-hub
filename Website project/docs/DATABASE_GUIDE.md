# Database Guide

## Current database file

The live local database is:

`instance/opportunities.db`

This database is created automatically by the app and can also be initialized using:

```powershell
.venv\Scripts\python.exe scripts\db_tools.py init
```

## Database schema file

The standalone SQL schema is:

`data/db_schema.sql`

This file is useful if you want to study the structure separately from Python code.

## Current tables

### `sources`

This table stores the websites or portals we track.

Important columns:

- `id`: unique source id
- `name`: source name
- `category`: government, institute, international, etc.
- `base_url`: main tracked URL
- `notes`: explanation of why the source matters
- `last_checked`: date of latest manual review
- `is_priority`: whether the source is important for the project

### `opportunities`

This table stores actual internship, scholarship, fellowship, and program entries.

Important columns:

- `title`: opportunity title
- `slug`: unique URL-friendly identifier
- `opportunity_type`: internship, scholarship, fellowship, portal, etc.
- `organization`: host organization
- `field`: subject area or category
- `level`: school, UG, PG, PhD, etc.
- `region`: India or international region
- `mode`: in-person, online, hybrid, portal, etc.
- `status`: open now, seasonal, rolling, closed, etc.
- `summary`: short readable explanation
- `eligibility`: who can apply
- `benefits`: stipend, support, or value
- `application_start`: opening date or cycle note
- `application_end`: closing date or cycle note
- `duration`: program length
- `stipend`: financial support if available
- `location`: city/country or host centre
- `source_id`: link to `sources.id`
- `source_url`: official source page
- `apply_url`: application page if separate
- `pdf_url`: PDF notice link if available
- `pdf_title`: PDF name
- `pdf_summary`: extracted or written summary of the PDF
- `tags_json`: tags stored as JSON text
- `featured`: whether it is highlighted on the homepage

## Why SQLite was chosen first

SQLite is a good starting database because:

- it is simple
- it lives as one file
- it is easy to learn
- it works well for local development
- it avoids extra setup at the beginning

## When to upgrade later

If the project becomes public and actively updated online, then a stronger hosted database like PostgreSQL would be better.

Reasons:

- safer for concurrent access
- better for public deployments
- better for scaling
- works more naturally with hosted platforms

## Useful commands

Check stats:

```powershell
.venv\Scripts\python.exe scripts\db_tools.py stats
```

Create backup:

```powershell
.venv\Scripts\python.exe scripts\db_tools.py backup
```

Seed database:

```powershell
.venv\Scripts\python.exe scripts\seed_data.py
```
