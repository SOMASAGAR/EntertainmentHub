# EntertainmentHub — Deployment

## 1. Overview

EntertainmentHub is deployed as a production Django web application using Render.

The production infrastructure uses:

- Render — Application hosting.
- Neon PostgreSQL — Production database.
- Cloudinary — Media and poster storage.
- Gunicorn — Production application server.
- WhiteNoise — Static file serving.

## 2. Production Website

**Live Application:**

https://entertainmenthub-5asn.onrender.com

**Source Code:**

https://github.com/SOMASAGAR/EntertainmentHub

## 3. Deployment Architecture

The production architecture consists of the following services:

1. GitHub stores the application source code.
2. Render retrieves the source code and builds the Django application.
3. Gunicorn runs the Django application.
4. Neon PostgreSQL stores production application data.
5. Cloudinary stores and delivers movie and TV series posters.
6. WhiteNoise serves collected static files.

## 4. Database Configuration

**Production Database:** Neon PostgreSQL

The application connects to Neon PostgreSQL using the `DATABASE_URL` environment variable.

Database configuration is managed through Django settings.

SQLite remains available for local development.

## 5. Media Storage Configuration

Cloudinary is used to store and deliver uploaded entertainment posters.

The following environment variables are configured:

- CLOUDINARY_CLOUD_NAME
- CLOUDINARY_API_KEY
- CLOUDINARY_API_SECRET

Media storage is integrated through a custom Django storage backend.

## 6. Static File Configuration

WhiteNoise handles static file serving in production.

The static files are collected during the Render build process.

**Build Command:**

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

**Static Files Backend:**

```python
whitenoise.storage.CompressedManifestStaticFilesStorage
```

## 7. Application Server

Gunicorn is used as the production WSGI application server.

**Start Command:**

```bash
gunicorn blogproject1.wsgi:application
```

## 8. Environment Variables

The production environment uses the following configuration variables:

| Variable | Purpose |
|---|---|
| DATABASE_URL | PostgreSQL connection |
| DJANGO_SECRET_KEY | Django security key |
| DJANGO_DEBUG | Production debug setting |
| DJANGO_ALLOWED_HOSTS | Allowed application hosts |
| DJANGO_CSRF_TRUSTED_ORIGINS | Trusted CSRF origins |
| CLOUDINARY_CLOUD_NAME | Cloudinary account configuration |
| CLOUDINARY_API_KEY | Cloudinary API authentication |
| CLOUDINARY_API_SECRET | Cloudinary API authentication |

**Security Note:** Actual environment variable values and credentials must never be committed to the public GitHub repository.

## 9. Deployment Workflow

The deployment workflow:

1. Develop and test application changes locally.
2. Commit changes using Git.
3. Push the source code to GitHub.
4. Render retrieves the updated repository.
5. Render installs dependencies.
6. Static files are collected.
7. Gunicorn starts the Django application.
8. The deployed application becomes available through its production URL.

## 10. Production Configuration

The production application uses:

- Django debug mode disabled.
- PostgreSQL database connection.
- Cloudinary media storage.
- WhiteNoise static file serving.
- Gunicorn application server.
- Environment-based configuration.

## 11. Deployment Status

EntertainmentHub V1 has been successfully deployed.

The production website supports the implemented V1 functionality, including authentication, movie and TV series catalogues, personal ratings, reviews, comments, genres, tags, collections, and Top 10 lists.

## 12. Future Deployment Improvements

Potential improvements for future versions:

- Automated CI/CD workflows.
- Automated deployment testing.
- Production error monitoring.
- Database backup and recovery procedures.
- Deployment health checks.
- Improved application performance monitoring.

## 13. Summary

EntertainmentHub uses a cloud-based deployment architecture combining Render, Neon PostgreSQL, Cloudinary, Gunicorn, and WhiteNoise.

This infrastructure supports the production deployment of the Django application.
