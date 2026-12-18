# EntertainmentHub — Project Overview

**Project Name:** EntertainmentHub  
**Version:** 1.0  
**Project Type:** Full-Stack Web Application  
**Category:** Entertainment Discovery and Review Platform  
**Development Status:** V1 Completed  
**Deployment Status:** Live  

---

## 1. Introduction

EntertainmentHub is a full-stack entertainment discovery and review platform developed using Python and Django.

The platform provides users with a centralized place to explore movies and television series, discover entertainment across different genres, browse curated collections, submit personal ratings, read reviews and participate through comments.

The application combines entertainment discovery, content organization and user interaction within a single web platform.

## 2. Project Vision

The vision of EntertainmentHub is to create an organized entertainment platform where users can discover, explore, evaluate and organize movies and television series.

Rather than focusing exclusively on entertainment listings, the platform combines discovery features with personal ratings, reviews, comments and curated collections.

## 3. Project Objectives

The primary objectives are:

1. Develop a centralized movie and TV series discovery platform.
2. Organize entertainment content through genres and tags.
3. Provide detailed information about movies and television series.
4. Allow users to submit personal movie ratings.
5. Support user-generated comments and reviews.
6. Create curated entertainment collections.
7. Provide secure user registration and authentication.
8. Develop an administrative content management system.
9. Deploy the application using cloud-based infrastructure.
10. Build a scalable foundation for future development.

## 4. Target Users

EntertainmentHub is designed for:

- Movie enthusiasts.
- Television series enthusiasts.
- Entertainment explorers.
- Users interested in curated movie collections.
- Users who want to record and share personal entertainment opinions.

## 5. Core Application Modules

### 5.1 Movie Module
Manages movie listings, posters, descriptions, genres, tags, cast information and personal ratings.

### 5.2 TV Series Module
Manages television series listings, posters, descriptions, genres, tags and related information.

### 5.3 Authentication Module
Handles user registration, login, logout and authenticated interactions.

### 5.4 Review Module
Provides functionality for managing and displaying entertainment reviews.

### 5.5 Comment Module
Allows authenticated users to participate through comments.

### 5.6 Rating Module
Supports personal movie ratings on a 1–10 scale.

### 5.7 Genre and Tag Module
Organizes entertainment content into searchable and filterable categories.

### 5.8 Collection Module
Organizes movies into curated collections with ranked entries.

### 5.9 Administration Module
Uses Django Admin for managing application content and records.

## 6. Technology Architecture

### Backend
- Python
- Django

### Frontend
- HTML5
- CSS3
- JavaScript

### Database
- SQLite — Local development
- PostgreSQL — Production
- Neon — Managed PostgreSQL hosting

### Media Storage
- Cloudinary

### Static File Management
- WhiteNoise

### Application Server
- Gunicorn

### Hosting and Version Control
- Render
- Git
- GitHub

## 7. Infrastructure Architecture

EntertainmentHub uses a distributed production architecture.

| Component | Responsibility |
|---|---|
| Django | Application logic and request processing |
| Render | Application hosting |
| Neon | Production database |
| Cloudinary | Image and media delivery |
| WhiteNoise | Static file serving |
| GitHub | Source code management |

The Django application communicates with Neon for database operations and Cloudinary for media delivery.

## 8. Version 1.0 Scope

The first version focuses on establishing the essential entertainment discovery and interaction features.

### Included in V1

- Movie discovery.
- TV series discovery.
- Movie and TV series detail pages.
- Genre-based organization.
- Tag-based organization.
- Personal movie ratings.
- User authentication.
- Comments.
- Reviews.
- Curated collections.
- Top 10 lists.
- Django administration.
- Cloud-based media storage.
- Production deployment.

### Excluded from V1

Advanced features and larger expansions are reserved for future versions rather than included in the initial release.

## 9. Deployment Information

**Production Website:**

https://entertainmenthub-5asn.onrender.com

**GitHub Repository:**

https://github.com/SOMASAGAR/EntertainmentHub

**Production Infrastructure:**
- Application: Render
- Database: Neon PostgreSQL
- Media Storage: Cloudinary

## 10. Future Development Direction

Future versions may introduce:

- Enhanced personal rating management.
- Advanced recommendation functionality.
- User profile management.
- Watchlists and favourites.
- Improved search functionality.
- Additional collection management features.
- Enhanced user experience.
- Additional entertainment categories.

These improvements will be evaluated and implemented separately from the completed V1 release.

## 11. Project Status

**EntertainmentHub V1.0 — Completed and Deployed.**

The initial application has been developed, deployed and tested in its production environment.

Future development will continue through separately managed versions while preserving the stability of the completed V1 release.

---

**Developed by: Sagar**

**EntertainmentHub — Discover. Watch. Review.**
