# CECOLLINS Portfolio

Personal portfolio website for Collins Ejiofor, Software Developer and Founder of EAGLE-TECH.

## Features

- Responsive portfolio homepage
- Database-managed project portfolio
- Django administration
- Contact form with validation and honeypot spam protection
- EAGLE-TECH branding and logo
- PostgreSQL-ready production configuration
- WhiteNoise static-file serving

## Technology

- Python 3.11
- Django 5.2
- SQLite for local development
- PostgreSQL for production
- Gunicorn
- WhiteNoise

## Local development

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Apply database migrations:

```powershell
python manage.py migrate
```

Run the development server:

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Django administration

Create an administrator account if one does not already exist:

```powershell
python manage.py createsuperuser
```

Administration is available at `/admin/`.

## Tests

Run the application tests:

```powershell
python manage.py test contact projects --verbosity 2
```

## Static files

Collect static assets for production:

```powershell
python manage.py collectstatic --noinput
```

## Production environment variables

Configure these variables in the hosting provider:

- `DJANGO_DEBUG=False`
- `DJANGO_SECRET_KEY`: a strong, randomly generated secret
- `DJANGO_ALLOWED_HOSTS`: the deployed hostname
- `CSRF_TRUSTED_ORIGINS`: the HTTPS origin
- `DATABASE_URL`: a persistent PostgreSQL connection URL

Production settings reject missing secrets and SQLite databases.

## Render deployment

The repository includes `render.yaml` for a Render Blueprint.

Before deployment:

1. Push this project to its own GitHub repository.
2. Connect that repository to Render.
3. Review the Blueprint configuration.
4. Provision a persistent PostgreSQL database.
5. Supply its connection URL as `DATABASE_URL`.
6. Apply the Blueprint and inspect the deployment logs.
7. Create a production administrator using Render Shell.

The local SQLite database is not uploaded to GitHub. Existing local administrator accounts, project records and contact messages are not automatically transferred to production.

## Security

Do not commit:

- `.env` files containing real credentials
- Django secret keys
- SQLite databases
- Virtual environments
- Local backups
- Uploaded private data

See `.gitignore` for excluded files.


### Important database retention warning

Render free PostgreSQL databases expire after 30 days. Do not use a
free database for permanent portfolio data or contact submissions.
Choose a paid persistent PostgreSQL plan before deploying a live site.
