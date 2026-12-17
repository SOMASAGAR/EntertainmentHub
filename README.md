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
EntertainmentHub/
├── accounts/
├── blogproject1/
├── catalog/
├── comments/
├── core/
│   ├── static/
│   └── templates/
├── media/
│   └── posters/
├── recommendations/
├── reviews/
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SOMASAGAR/EntertainmentHub.git
cd EntertainmentHub
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows CMD:

```cmd
venv\Scripts\activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the same directory as `manage.py`.

Add:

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

**Database note:** The SQLite database is excluded from this repository. Running migrations creates the database schema, but does not automatically restore the original movie, TV series, collection, or user records.

## 🗄 Database

SQLite is used for local development.

Django ORM manages:
- Movies
- TV series
- Genres
- Tags
- Collections
- Comments
- Reviews
- Personal ratings

## 🔒 Security

- Environment-based Django secret key.
- `.env` excluded from Git.
- Database excluded from Git.
- Password validation.
- Django authentication and CSRF protection.
- Separate development and production configuration.

## 🚀 Project Status

**Version 1.0 — Development completed; deployment preparation in progress.**

## 🔮 Future Improvements

- Improved personal rating experience.
- Expanded user review functionality.
- Advanced recommendation features.
- Additional collection management.
- Production deployment and performance improvements.

## 👨‍💻 Developer

Developed as a Python and Django full-stack portfolio project.

**EntertainmentHub — Discover. Watch. Review.**