# Freya — publishing site

A Django site for a publishing house / imprint: home, services, events,
authors showcase, and contact. Built as a small Django portfolio piece
deployable on a single VPS behind Caddy.

## Features

- **Home** — services overview + recent events callout.
- **Services** — editorial, design, distribution, marketing.
- **Events** — book launches / readings / signing events with per-event cards.
- **Authors** — author showcase grid with bios + photos + titles.
- **Contact** — Signal QR code (via the shared `signal_qr.py` template tag).
- **Admin** — protected by a non-obvious URL + IP allowlist + basic auth.

## Tech stack

- Django 5 + gunicorn behind Caddy (Let's Encrypt)
- SQLite for the app DB
- `signal_qr.py` reusable Django template tag (shared pattern across all
  sibling portfolio Django sites)
- ufw + fail2ban + per-path basic-auth

## Layout

```
freya/                   # Django project (settings, urls, wsgi, asgi)
publishing/              # main app — views, forms, models
templates/               # base + per-page HTML
static/css/base.css      # site styling
```

## Deploy

A standard Django 5 setup — point a Caddyfile at the gunicorn socket on
127.0.0.1 and you're live. Configuration is via environment variables read
in `freya/settings.py`.

## License

MIT — see [LICENSE](LICENSE).
