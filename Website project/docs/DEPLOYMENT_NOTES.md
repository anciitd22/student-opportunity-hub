# Deployment Notes

## Current situation

The website works locally, but it is not publicly deployed yet.

Local run command:

```powershell
.venv\Scripts\python.exe app.py
```

Local URL:

`http://127.0.0.1:5000`

## Public deployment plan

The easiest public preview path for this project is Render.

Why:

- good support for Flask apps
- easy public URL with `onrender.com`
- simple GitHub-based deployment flow

## Files already prepared for deployment

- `render.yaml`
- `requirements.txt`

## Important warning about the current database

The app currently uses SQLite:

`instance/opportunities.db`

This is good for local learning and development, but for a hosted public version:

- SQLite is not ideal if the app is edited online a lot
- some free platforms use ephemeral storage
- your data can disappear after redeploys if storage is not persistent

## Better production path later

When the project is more mature, move to:

- PostgreSQL for the database
- hosted file/object storage if PDFs need to be stored directly
- scheduled job or cron-based update automation

## Public link expectations

If deployed to Render, the free public link would usually look like:

`https://student-opportunity-hub.onrender.com`

This is only an example format. The exact URL is assigned after deployment.
