# 🎬 EntertainmentHub

### Discover. Watch. Review.

EntertainmentHub is a Django-based entertainment discovery and review platform for exploring movies and TV series, browsing genres and tags, discovering curated collections, sharing comments, and managing personal movie ratings.

## ✨ Features

### 🎥 Movie Discovery
- Browse movie listings and details.
- Filter movies by genres and tags.
- Search for movies.
- View posters, release years, languages, directors, cast, and storylines.

### 📺 TV Series Discovery
- Browse TV series and their details.
- Filter series by genres and tags.
- Search for TV series.
- Explore series information, languages, and cast.

### ⭐ Personal Ratings
- Rate movies from 1 to 10.
- Update previously submitted ratings.
- View saved personal ratings.

### 💬 Comments
- Authenticated users can submit comments.
- View comments on movie and TV series pages.
- Comments are saved in the database.

### 📝 Reviews
- Dedicated reviews section.
- Display movie and TV series reviews.
- Manage review entries through Django Admin.

### 📚 Collections
- 10 curated movie collections.
- 10 movies per collection.
- Ranked collection entries.
- Dedicated collection detail pages.

### 🔐 Authentication
- User registration.
- Login and logout.
- Django authentication system.
- Protected user interactions.

### 🛠 Django Administration
- Manage movies and TV series.
- Manage genres and tags.
- Manage collections.
- Manage reviews and application data.

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive functionality |
| Pillow | Image handling |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
blogproject1/
├── accounts/
├── blogproject1/
├── catalog/
├── comments/
├── core/
├── media/
│   └── posters/
├── recommendations/
├── reviews/
├── .env
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd blogproject1
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the same directory as `manage.py`.

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Generate a new secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Never publish your actual secret key.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application:

`http://127.0.0.1:8000/`

Django Admin:

`http://127.0.0.1:8000/admin/`

## 🗄 Database

SQLite is used for local development. Django ORM manages movies, series, genres, tags, collections, comments, reviews, and personal ratings.

## 🔒 Security

- Environment-based Django secret key.
- `.env` excluded from Git.
- Password validation.
- Django authentication and CSRF protection.
- Separate development and production configuration.

## 🚀 Project Status

**Version 1.0 — V1 finalization and deployment preparation.**

## 🔮 Future Improvements

- Improved personal rating experience.
- Expanded user review functionality.
- Advanced recommendation features.
- Additional collection management.
- Production deployment and performance improvements.

## 👨‍💻 Developer

Developed as a Python and Django full-stack portfolio project.

**EntertainmentHub — Discover. Watch. Review.**