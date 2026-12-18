# EntertainmentHub — Technology Stack

## 1. Project Overview

EntertainmentHub is a full-stack web application developed using Python and Django. It combines a web-based frontend, server-side application logic, relational database storage, and cloud-based media hosting.

## 2. Backend Technologies

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Django | Backend web framework |
| Django ORM | Database operations |
| Django Authentication | User authentication and account management |
| Gunicorn | Production application server |

## 3. Frontend Technologies

| Technology | Purpose |
|---|---|
| HTML5 | Webpage structure |
| CSS3 | Styling and layouts |
| JavaScript | Frontend interactions |

## 4. Database Technologies

| Technology | Purpose |
|---|---|
| SQLite | Local development database |
| Neon PostgreSQL | Production database |
| Django ORM | Database interaction and model management |

## 5. Media and Static File Management

| Technology | Purpose |
|---|---|
| Cloudinary | Cloud-based image and poster storage |
| WhiteNoise | Static file serving |
| Django Staticfiles | Static asset collection and management |

## 6. Deployment and Hosting

| Technology | Purpose |
|---|---|
| Render | Application hosting and deployment |
| Neon | Managed PostgreSQL database |
| Cloudinary | External media storage |
| Gunicorn | Production WSGI server |

## 7. Development Tools

| Tool | Purpose |
|---|---|
| Visual Studio Code | Code editor |
| Git | Version control |
| GitHub | Source code hosting and project management |
| Windows CMD | Local command-line development |

## 8. Application Architecture

The application follows a Django-based architecture:

1. Users interact with the frontend through a web browser.
2. Django handles requests, application logic, authentication, and routing.
3. Django ORM communicates with the configured database.
4. Cloudinary stores and delivers media assets.
5. Render hosts the production application.

## 9. Environment Architecture

**Local Development**
- Python
- Django
- SQLite
- Local development environment

**Production**
- Django
- Gunicorn
- Neon PostgreSQL
- Cloudinary
- WhiteNoise
- Render

## 10. Version 1 Technology Summary

EntertainmentHub V1 uses a Python and Django backend with an HTML, CSS, and JavaScript frontend. SQLite supports local development, while Neon PostgreSQL is used in production. Cloudinary manages media storage, and Render provides application hosting.

## 11. Future Technology Improvements

Potential improvements for future versions:

- Django REST Framework
- Automated testing with pytest
- CI/CD workflows using GitHub Actions
- Advanced database optimization
- API-based integrations
- Improved application monitoring
