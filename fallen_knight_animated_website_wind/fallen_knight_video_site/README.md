# Fallen Knight — animated video scene

This version uses the video you supplied as the full-screen animated background. It loops continuously, muted, and scales to the browser window.

## Run locally (Windows)

Open Command Prompt in this folder and run each command separately:

```bat
py -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
set SITE_PASSWORD=choose-your-own-password
set SECRET_KEY=use-a-long-random-secret
py app.py
```

Open http://127.0.0.1:5000. Keep CMD open while viewing.

The password is not stored in the project. Set it in the same terminal window before starting the app.

## Deploy

Upload the project to a private GitHub repository and create a Render Web Service. Set SITE_PASSWORD in Render's Environment settings. Never commit passwords or secret keys.


The scene includes a quiet, looping wind ambience. Browsers block autoplay audio, so click **WIND OFF** once to turn it on; the button will change to **WIND ON**. The video itself remains muted.
