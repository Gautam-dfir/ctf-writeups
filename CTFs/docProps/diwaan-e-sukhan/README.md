# Diwaan-e-Sukhan

A fictional literary CTF website. Use only the published demo credentials, mehfil / poetry; it is not a real account system. No external services or personal credentials are required.

## Local

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. Login, read the story, and navigate to the literary puzzle endpoint. Each click reveals one verse and exactly one Morse symbol. Short and long pauses indicate letter and word boundaries. Refresh does not advance the sequence.

## Deploy (Render)

Use a private GitHub repository. Create a Python web service with build command `pip install -r requirements.txt` and start command `gunicorn --bind 0.0.0.0:$PORT app:app`. Set environment variable `SECRET_KEY` to a randomly generated value (e.g. `python -c "import secrets; print(secrets.token_hex(32))"`). The source code contains organizer-only solution data; never make the repository public during the event.

## Poetry

88 distinct classical couplets, manually transcribed in Roman Urdu. The authors' original works are public domain; spelling and attribution should be checked before publication. This is a curated starter list, not an automated download of a verified database. Reference collections: https://github.com/saadatm/ghalib and https://github.com/anas-rashid/divan-data. The story and site copy are fictional.

## Organizer checks

Run `python test_app.py` after installing dependencies. No database needed. Progress lives in the signed browser session and resets when cookies are removed or a new login is performed. Keep the secret key stable across deployments. Back-button/cached screenshots cannot be made impossible; this is a puzzle, not a secure history-erasure system.
