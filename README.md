<p align="center"><img src="assets/banner.svg" alt="django-starter" width="100%"></p>

[![CI](https://github.com/oyedelemartins480-lab/django-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/oyedelemartins480-lab/django-starter/actions/workflows/ci.yml) ![Django 5.2+](https://img.shields.io/badge/Django%205.2%2B-60a5fa?style=flat&labelColor=0e131b) ![Python 3.12+](https://img.shields.io/badge/Python%203.12%2B-60a5fa?style=flat&labelColor=0e131b) [![MIT](https://img.shields.io/badge/licence-MIT-8b98a9?style=flat)](LICENSE)

The first evening of every Django project goes on the same things: splitting settings, switching to email login, getting static files to work in production. This has them done, with nothing you'd have to rip out.

<p align="center"><img src="assets/home.png" alt="The starter home page" width="74%"> <img src="assets/signup.png" alt="The sign-up page on a phone" width="22%"></p>

## Start

```bash
git clone https://github.com/oyedelemartins480-lab/django-starter my-project && cd my-project
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Make yourself an admin with `python manage.py createsuperuser`.

## What's inside

| | |
| --- | --- |
| **Email login** | A custom user model with no username. `Ada@x.com` and `ada@x.com` are one account, enforced by the database |
| **Full account flow** | Sign up, log in, log out, reset password, all styled |
| **One settings file** | Development and production differ only in environment variables |
| **Static files** | WhiteNoise, compressed and cached, no extra server needed |
| **Any database** | SQLite until you set `DATABASE_URL` |
| **`/healthz`** | Checks the database too, for uptime monitors |
| **Tests** | Including one that fails if you forget a migration |

**Not inside, on purpose:** Docker, Celery, an API framework, a CSS framework. Add them when the project asks for them.

## Why a custom user on day one

Django's own docs recommend it, because changing the user model after your first migration is painful. Even if you want nothing special today, you have a place to add a phone number tomorrow: [`accounts/models.py`](accounts/models.py).

## It fails safely

- `DEBUG` is **off** unless you turn it on, so forgetting it in production can't leak error pages.
- With `DEBUG` off and no `SECRET_KEY`, it refuses to start instead of running with a guessable key.
- HTTPS redirects, secure cookies and HSTS switch on by themselves outside development.

## Deploy

Works on any host that runs Python. Set these:

```
SECRET_KEY              python -c "import secrets; print(secrets.token_urlsafe(50))"
ALLOWED_HOSTS           example.com
CSRF_TRUSTED_ORIGINS    https://example.com
DATABASE_URL            postgres://user:pass@host/db     (also: pip install "psycopg[binary]")
```

```bash
python manage.py collectstatic --noinput && python manage.py migrate
gunicorn config.wsgi
```

The app trusts the `X-Forwarded-Proto` header to know a request came over HTTPS. That is right behind a normal host's proxy, and wrong if the app faces the internet directly.

## Make it yours

Change "Your project" in `templates/base.html`, the colours at the top of `static/site.css`, and `TIME_ZONE` if you're not in Lagos.

```bash
python manage.py test
```

## Licence

MIT. See [LICENSE](LICENSE).

---

Built by [Martins Oyedele](https://wmars.live) in Lagos, Nigeria.
