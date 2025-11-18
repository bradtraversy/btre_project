<div align="center">

# 🏡 BT Real Estate — Django App

![Python](https://img.shields.io/badge/Python-3.8-blue.svg) ![Django](https://img.shields.io/badge/Django-2.2.13-092E20.svg) ![Conda](https://img.shields.io/badge/Conda-environment-green.svg)

Simple and reliable real‑estate listings built on Django — browse, search, inquire, and manage properties with an admin back office.

</div>

> Local development is preconfigured for Conda + SQLite. Base settings target PostgreSQL for production.

---

## 🧭 Table of Contents
- [📌 Overview](#overview)
- [🚀 Quick Start (SQLite)](#quick-start)
- [🛠 Prerequisites](#prerequisites)
- [🛢 Optional: PostgreSQL Setup](#postgresql-setup)
- [📂 Project Structure](#project-structure)
- [⚙️ How It Works](#how-it-works)
- [🧱 Architecture](#architecture)
- [🧰 Tech Stack](#tech-stack)
- [🖼 Static & Media](#static-and-media)
- [🔐 Admin & Data](#admin-and-data)
- [💡 VS Code Tips](#vscode-tips)
- [🐛 Troubleshooting](#troubleshooting)
- [🚢 Deployment Notes](#deployment-notes)
- [📚 References](#references)

---

<a id="overview"></a>

## 📌 Overview
This repository contains a Django project (`btre`) separated into focused apps:
- `pages`: landing, about
- `listings`: property catalog, detail pages, search
- `realtors`: broker/agent profiles
- `accounts`: login, register, logout, dashboard
- `contacts`: inquiry form processing

`btre/settings.py` defines the base configuration (PostgreSQL). A per‑developer override `btre/local_settings.py` (git‑ignored) switches local dev to SQLite safely.

Tip: If you’re new here, start with 👉 [🚀 Quick Start (SQLite)](#quick-start).

<a id="features"></a>

## ✨ Features
- Home and About pages with a clean UI
- Listings grid, detail pages, and robust search (keyword/city/state/bedrooms/price)
- User accounts: register, login, logout, dashboard
- Contact/inquiry flow (email send stub ready to enable)
- Admin panel to manage realtors and listings

<a id="tech-stack"></a>

## 🧰 Tech Stack
- Django 2.2.13
- Python 3.8 (Conda)
- SQLite (dev) → PostgreSQL (prod)
- Pillow for images
- Bootstrap, Font Awesome, Lightbox for frontend assets

<a id="how-it-works"></a>

## ⚙️ How It Works
- Requests route through `btre/urls.py` to per‑app `urls.py` modules.
- Views render templates under `templates/` using a shared `base.html` and partials.
- `listings` queries model data and passes context to templates.
- `contacts` persists inquiries; the email send is stubbed (ready to enable).
- Media (uploaded photos) live under `media/` and are served in dev.

<a id="architecture"></a>

## 🧱 Architecture
- Settings: `btre/settings.py` + `btre/local_settings.py` override
- Templates: `templates/` (`base.html`, partials, app templates)
- Static: `btre/static/` (CSS/JS/fonts/images)
- Media: `media/` (runtime uploads)

```
Client → urls.py → views.py → templates → response
              ↘ models.py
```

<a id="project-structure"></a>

## 📂 Project Structure
```
btre_project/
  manage.py
  requirements.txt
  .gitignore
  btre/
    __init__.py
    settings.py
    urls.py
    wsgi.py
    local_settings.py      # dev-only override (git-ignored in most setups)
    static/
      css/  js/  img/  webfonts/
  pages/
    __init__.py  admin.py  apps.py  models.py  urls.py  views.py  migrations/
  listings/
    __init__.py  admin.py  apps.py  models.py  urls.py  views.py  choices.py  migrations/
  realtors/
    __init__.py  admin.py  apps.py  models.py  views.py  migrations/   # no urls.py (not routed directly)
  accounts/
    __init__.py  admin.py  apps.py  models.py  urls.py  views.py  migrations/
  contacts/
    __init__.py  admin.py  apps.py  models.py  urls.py  views.py  migrations/
  templates/
    base.html
    admin/base_site.html
    accounts/*.html
    listings/*.html
    pages/*.html
    partials/_*.html
```

<a id="prerequisites"></a>

## 🛠 Prerequisites
- Windows PowerShell (commands below use PowerShell)
- Conda (Miniconda/Anaconda)
- Optional: PostgreSQL 12+ (for Postgres mode)

### About `environment.yml` (optional)
- Some teams choose not to commit `environment.yml` because Conda specs can be OS/solver specific and may include binary constraints that differ by platform. In those cases, contributors can either create the file locally or build the environment ad‑hoc.
- This project works with either approach. If you don't have `environment.yml`, use one of the options below.

Create a local `environment.yml` (recommended for Conda users):

```yaml
name: btre
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.8
  - pip
  - pillow=10.0.1
  - pytz=2018.5
  - psycopg2=2.8.6
  - pip:
      - Django==2.2.13
```

Then run:

```powershell
conda env create -f .\environment.yml
conda activate btre
```

Or, create the Conda env ad‑hoc (no file needed):

```powershell
conda create -n btre -c conda-forge python=3.8 pillow=10.0.1 pytz=2018.5 psycopg2=2.8.6
conda activate btre
pip install Django==2.2.13
```

<a id="quick-start"></a>

## 🚀 Quick Start (SQLite)
Local dev uses SQLite via `btre/local_settings.py`.

```powershell
# 1) Open a terminal in the project root (this folder)
# If you're not already here, change directory to your local path, e.g.:
Set-Location "path\to\btre_project"

# 2) Choose ONE environment option
# 2A) Conda (recommended)
conda env create -f .\environment.yml
conda activate btre

# 2B) Python venv (no Conda)
# Requires Python 3.8 installed and on PATH
py -3.8 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
# Install only what SQLite needs for dev (Postgres driver optional; see below)
pip install Django==2.2.13 Pillow==10.0.1 pytz==2018.5

# 3) Apply migrations and create an admin user
python manage.py migrate
python manage.py createsuperuser

# 4) Run the development server
python manage.py runserver
```

Open http://127.0.0.1:8000/  (Admin: http://127.0.0.1:8000/admin/)

Linux/macOS venv equivalent (bash):

```bash
# From the project root
python3.8 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install Django==2.2.13 Pillow==10.0.1 pytz==2018.5
```

<a id="postgresql-setup"></a>

## 🛢 Optional: PostgreSQL Setup
Run with Postgres instead of SQLite.

1) Install PostgreSQL (if needed)
- Get it from https://www.postgresql.org/download/ and ensure the service is running. Having `psql` on PATH helps for `dbshell`.

2) Point Django at Postgres
- Option A — disable the SQLite override (use base Postgres settings in `btre/settings.py`):
```powershell
Rename-Item .\btre\local_settings.py local_settings.backup.py
```
- Option B — keep `local_settings.py` but make it Postgres (replace DB block):
```python
# btre/local_settings.py
DATABASES = {
  'default': {
    'ENGINE': 'django.db.backends.postgresql',
    'NAME': 'btredb',
    'USER': 'postgres',
    'PASSWORD': '123456',
    'HOST': 'localhost',
    'PORT': '5432',
  }
}
```

3) Create the database (and optional dedicated user)
- In `psql` or pgAdmin:
```sql
CREATE DATABASE btredb;
-- optional: create a dedicated app user instead of the 'postgres' superuser
-- CREATE USER btreadmin WITH PASSWORD 'change-me';
-- GRANT ALL PRIVILEGES ON DATABASE btredb TO btreadmin;
```
If you created a dedicated user, update the `USER`/`PASSWORD` in settings accordingly.

4) Activate your environment
```powershell
# Conda
conda activate btre
# Python venv on Windows (PowerShell)
# .\.venv\Scripts\Activate.ps1
# Linux/macOS (bash)
# source .venv/bin/activate
```

5) Install the Postgres driver (only for Python venv users)
- Conda users already have `psycopg2` from `environment.yml`.
```powershell
pip install psycopg2-binary==2.9.9
```

6) Apply migrations and run
```powershell
python manage.py migrate
python manage.py runserver
```

Optional: verify DB connectivity
```powershell
python manage.py dbshell
```
If `dbshell` cannot find `psql`, add your PostgreSQL `bin` folder to PATH or use pgAdmin instead.

Restore SQLite by renaming the file back to `btre/local_settings.py`.

<a id="vscode-tips"></a>

## 💡 VS Code Tips
- Interpreter: Command Palette → "Python: Select Interpreter" → pick `btre`
- Debugging: add a Django config for `manage.py runserver`

Example `.vscode/launch.json` (optional):
```json
{
  "version": "0.2.0",
  "configurations": [{
    "name": "Django: Runserver",
    "type": "python",
    "request": "launch",
    "program": "${workspaceFolder}/manage.py",
    "args": ["runserver"],
    "django": true,
    "console": "integratedTerminal",
    "justMyCode": true
  }]
}
```

<a id="static-and-media"></a>

## 🖼 Static & Media
- Static files are served from `btre/static/` in dev.
- Uploaded listing photos are stored in `media/`.
- The Lightbox loader is inlined to avoid missing GIFs during dev.

<a id="admin-and-data"></a>

## 🔐 Admin & Data
1. Create a superuser: `python manage.py createsuperuser`
2. Log in at `/admin` and add at least one `Realtor`
3. Create `Listing` entries (each references a `Realtor`)

<a id="troubleshooting"></a>

## 🐛 Troubleshooting
- Conda solver issues with old packages: this project installs Django via pip and `psycopg2` via conda (`2.8.6`) compatible with Python 3.8.
- psycopg2 build failures on Windows: avoid building wheels; rely on conda `psycopg2` per `environment.yml`.
- Static 404s: ensure files live under `btre/static/` and you're using `runserver`.
- Postgres connection errors: confirm credentials in `btre/settings.py` and that `local_settings.py` isn't overriding to SQLite.
- Port already in use: run `python manage.py runserver 8001`.

<a id="deployment-notes"></a>

## 🚢 Deployment Notes
- Set `DEBUG = False` and configure `ALLOWED_HOSTS`.
- Provide a strong `SECRET_KEY` via environment or a secure settings module.
- Use PostgreSQL (or another production DB) and TLS.
- Run `python manage.py collectstatic` and serve static files via your web server/CDN.
- Use a WSGI server (gunicorn/uwsgi) behind a reverse proxy.

<a id="references"></a>

## 📚 References
- Django 2.2 docs — https://docs.djangoproject.com/en/2.2/
- Conda environments — https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html
- Django static files — https://docs.djangoproject.com/en/2.2/howto/static-files/
- Deployment checklist — https://docs.djangoproject.com/en/2.2/howto/deployment/checklist/

---

## 🙏 Acknowledgments
- Brad Traversy — original BT Real Estate tutorial and inspiration: https://github.com/bradtraversy/btre_project
- Django core team and contributors for a solid web framework
- Frontend assets: Bootstrap, Font Awesome, Lightbox
- Conda community for reliable Python packaging on Windows

## 💬 Support
If you run into issues or have questions:
- Check the Issues page: https://github.com/itsA-D/btre_project/issues
- Open a new issue with details about your OS, Python version, and steps to reproduce
- For upstream discussion, see: https://github.com/bradtraversy/btre_project/issues

---

**Made with ❤️ by [itsA-D](https://github.com/itsA-D)**
