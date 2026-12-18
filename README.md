# 🎬 EntertainmentHub

### Discover. Watch. Review.

**EntertainmentHub** is a full-stack entertainment discovery and review platform built with Python and Django. It allows users to explore movies and TV series, browse genres and tags, discover curated collections, share reviews and comments, and manage personal movie ratings.

🌐 **Live Application:** https://entertainmenthub-5asn.onrender.com

💻 **GitHub Repository:** https://github.com/SOMASAGAR/EntertainmentHub

🏷️ **Current Release:** V1.0.0

---

# 📸 Screenshots

Explore the EntertainmentHub application through its interface and features.

All screenshots are stored in `docs/screenshots/`.

### 1. Homepage

![EntertainmentHub Homepage](docs/screenshots/homepage.png)

### 2. Trending Movies

![Trending Movies](docs/screenshots/trending-movies.png)

### 3. Movie Catalogue

![Movie Catalogue](docs/screenshots/movie-catalogue.png)

![Movie Catalogue — View 2](docs/screenshots/movie-catalogue-1.png)

![Movie Catalogue — View 3](docs/screenshots/movie-catalogue-2.png)

![Movie Catalogue — View 4](docs/screenshots/movie-catalogue-3.png)

### 4. Movie Details

![Movie Details](docs/screenshots/movie-details.png)

### 5. TV Series

![TV Series](docs/screenshots/tv-series.png)

### 6. TV Series Details

![TV Series Details](docs/screenshots/tv-details.png)

### 7. Collections

![EntertainmentHub Collections](docs/screenshots/collection.png)

### 8. Top 10 Lists

![Top 10 Lists](docs/screenshots/top-10-lists.png)

### 9. Reviews

![EntertainmentHub Reviews](docs/screenshots/reviews.png)

### 10. Comments

![EntertainmentHub Comments](docs/screenshots/comments.png)

![Posting Comments](docs/screenshots/posting-comments.png)

### 11. Personal Ratings

![Personal Ratings](docs/screenshots/personal-ratings.png)

### 12. Genres and Tags

**Genres**

![Genres](docs/screenshots/genres.png)

**Tags**

![Tags](docs/screenshots/tags.png)

### 13. Search

![Search](docs/screenshots/search.png)

### 14. User Authentication

**Login**

![Login](docs/screenshots/login.png)

**Logout**

![Logout](docs/screenshots/logout.png)

---

# ✨ Features

## 🎥 1. Movie Discovery
- Browse movie listings and detailed information.
- Explore movies across multiple genres.
- Filter movies using genres and tags.
- Search for movies.
- View movie posters and release information.
- Explore languages, directors, cast members and storylines.
- View personal movie ratings.

## 📺 2. TV Series Discovery
- Browse TV series and their details.
- Explore series across different genres.
- Filter TV series using genres and tags.
- Search for TV series.
- View posters, languages, cast members and storylines.
- Read comments and reviews on TV series pages.

## ⭐ 3. Personal Ratings
- Rate movies on a scale of 1–10.
- Submit personal ratings.
- Update previously submitted ratings.
- View saved personal ratings.

## 💬 4. Comments
- Authenticated users can submit comments.
- View comments on movie and TV series pages.
- Comments are stored in the database.

## 📝 5. Reviews
- Dedicated reviews section.
- Browse movie and TV series reviews.
- Manage review entries through Django Admin.

## 🏷️ 6. Genres and Tags
- Browse entertainment content by genre.
- Explore movies and TV series using tags.
- Filter content based on categories.
- Manage genres and tags through Django Admin.

## 📚 7. Curated Collections
- 10 curated movie collections.
- 10 movies per collection.
- Ranked collection entries.
- Dedicated collection detail pages.
- Explore specially organized movie lists.

## 🔐 8. User Authentication
- User registration.
- User login and logout.
- Django authentication system.
- Protected user interactions.

## ⚙️ 9. Django Administration

Manage application content through Django Admin:

- Movies and TV series.
- Genres and tags.
- Collections and collection items.
- Reviews and comments.
- User accounts and application data.

---

# 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive functionality |
| SQLite | Local development database |
| PostgreSQL | Production database |
| Neon | Managed PostgreSQL hosting |
| Cloudinary | Image and media storage |
| WhiteNoise | Static file serving |
| Gunicorn | WSGI application server |
| Render | Application hosting |
| Git | Version control |
| GitHub | Source code management |

---

# 🏗️ System Architecture

EntertainmentHub uses Django for backend processing, Django ORM for database operations, Cloudinary for media storage and Render for production hosting.

## Production Architecture

```text
                  USERS
                    |
                    v
              HTTPS REQUEST
                    |
                    v
               RENDER HOSTING
                    |
                    v
             DJANGO APPLICATION
                    |
          +---------+---------+
          |                   |
          v                   v
      DJANGO ORM          CLOUDINARY
          |               MEDIA STORAGE
          v
     NEON POSTGRESQL

       STATIC FILES
            |
            v
         WHITENOISE
```

## Database Configuration

- SQLite is used for local development.
- Neon PostgreSQL is used for production.
- Django ORM handles database operations.
- Environment variables manage database configuration.

## Media Configuration

- Cloudinary stores movie and TV series posters.
- Django integrates with Cloudinary through a custom storage backend.
- Local media files are retained as development backups.

---

# 📁 Project Structure

```text
EntertainmentHub/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   └── ...
│
├── blogproject1/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│   └── storage/
│       └── cloudinary_storage.py
│
├── catalog/
│   ├── migrations/
│   ├── templates/
│   └── ...
│
├── comments/
│   ├── migrations/
│   └── ...
│
├── core/
│   ├── static/
│   ├── templates/
│   └── ...
│
├── media/
│   └── posters/
│
├── recommendations/
│   ├── migrations/
│   └── ...
│
├── reviews/
│   ├── migrations/
│   └── ...
│
├── docs/
│   ├── screenshots/
│   ├── CHANGELOG.md
│   ├── DATABASE_DESIGN.md
│   ├── DEPLOYMENT.md
│   ├── FEATURES.md
│   ├── PROJECT_OVERVIEW.md
│   └── TECHNOLOGY_STACK.md
│
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

*Note: This is a simplified overview of the project structure.*

---

# 🚀 Installation and Setup

Follow these steps to run EntertainmentHub locally.

## 1. Clone the repository

```bash
git clone https://github.com/SOMASAGAR/EntertainmentHub.git
```

Navigate into the project directory:

```bash
cd EntertainmentHub
```

## 2. Create a virtual environment

```bash
python -m venv venv
```

## 3. Activate the virtual environment

**Windows CMD:**

```bash
venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

## 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 5. Configure environment variables

Create a `.env` file in the same directory as `manage.py`.

Configure:

```env
DJANGO_SECRET_KEY=your-local-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

For Cloudinary integration, configure:

```env
CLOUDINARY_CLOUD_NAME=your-cloud-name
CLOUDINARY_API_KEY=your-api-key
CLOUDINARY_API_SECRET=your-api-secret
```

**Security:** Never publish actual secret keys, database credentials or API secrets.

## 6. Apply database migrations

```bash
python manage.py migrate
```

## 7. Create an administrator account

```bash
python manage.py createsuperuser
```

## 8. Start the development server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

Django Admin:

http://127.0.0.1:8000/admin/

### Database Note

The repository does not include the production database or its records. Running migrations creates the database schema but does not automatically restore the original movie, TV series, collection or user records.

---

# 🔒 Security

The application uses the following security practices:

- Environment-based Django secret key.
- `.env` excluded from Git.
- Database credentials excluded from Git.
- Password validation.
- Django authentication.
- CSRF protection.
- Separate development and production configuration.
- Production environment variables managed through Render.

---

# ☁️ Production Deployment

EntertainmentHub V1 is deployed using the following services:

| Service | Responsibility |
|---|---|
| Render | Django application hosting |
| Neon | PostgreSQL database hosting |
| Cloudinary | Poster and media storage |
| WhiteNoise | Static file serving |
| Gunicorn | WSGI application server |
| GitHub | Source code repository |

## Deployment Configuration

**Build Command:**

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

**Start Command:**

```bash
gunicorn blogproject1.wsgi:application
```

Production credentials and configuration are managed through environment variables.

## Live Application

https://entertainmenthub-5asn.onrender.com

*Note: The free Render instance may take additional time to respond after a period of inactivity.*

---

# 📌 Project Status

## EntertainmentHub — Version 1.0.0

**Status: Publicly deployed.**

V1 includes:

- Movie discovery.
- TV series discovery.
- Genres and tags.
- Search and filtering.
- Personal movie ratings.
- User authentication.
- Comments and reviews.
- Curated collections.
- Top 10 lists.
- Django administration.
- Neon PostgreSQL integration.
- Cloudinary media storage.
- Production deployment on Render.

---

# 🔮 Future Development — V2

Potential improvements planned for future versions:

- Enhanced personal rating experience.
- Expanded user review functionality.
- Advanced recommendation system.
- Additional collection management features.
- Improved search and filtering.
- User profiles and activity.
- Performance and interface improvements.
- Automated testing and quality improvements.
- Additional entertainment discovery features.

These are proposed improvements and are not part of the V1.0.0 release.

---

# 📚 Project Documentation

Detailed project documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| [Project Overview](docs/PROJECT_OVERVIEW.md) | Project vision, objectives and scope |
| [Features](docs/FEATURES.md) | Application functionality |
| [Technology Stack](docs/TECHNOLOGY_STACK.md) | Technologies and tools |
| [Database Design](docs/DATABASE_DESIGN.md) | Database documentation |
| [Deployment](docs/DEPLOYMENT.md) | Production deployment information |
| [Changelog](docs/CHANGELOG.md) | Version history and changes |
| [Screenshots](docs/screenshots/README.md) | Application screenshot gallery |

---

# 👨‍💻 Developer

**Developed by: Sagar**

EntertainmentHub was developed as a Python and Django full-stack portfolio project.

| Detail | Information |
|---|---|
| Project | EntertainmentHub |
| Version | 1.0.0 |
| Category | Entertainment Discovery & Review Platform |
| Backend | Python and Django |
| Frontend | HTML, CSS and JavaScript |
| Database | SQLite and PostgreSQL |
| Hosting | Render |
| Media Storage | Cloudinary |
| Repository | GitHub |

---

## 🎬 EntertainmentHub

### Discover. Watch. Review.
