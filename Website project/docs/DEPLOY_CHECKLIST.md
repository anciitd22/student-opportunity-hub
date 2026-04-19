# Deploy Checklist

## Goal

This file is the shortest practical checklist for making the project public.

## Before deploy

- Local site works with `.\run_local.ps1`
- Database is seeded
- `render.yaml` exists
- `requirements.txt` exists
- `app.py` binds with host and port environment variables
- `health` endpoint exists

## Still needed from you

- Create an empty GitHub repository in your account

Suggested name:

- `student-opportunity-hub`

## After repo creation

1. Push this code to the new GitHub repo
2. Connect the repo to Render
3. Create a free web service
4. Deploy
5. Note the assigned `onrender.com` URL
6. Test:
   - homepage
   - `/sources`
   - `/health`
   - `/api/opportunities`

## After public link exists

1. Update Android app URL in:
   `android/app/src/main/res/values/strings.xml`
2. Build APK with Android Studio or Android SDK tools
3. Test app on phone

## Current blocker

The project is deployment-prepared, but the public deployment cannot be completed until a target GitHub repository exists.
