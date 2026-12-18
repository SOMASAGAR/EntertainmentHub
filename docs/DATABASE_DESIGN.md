# EntertainmentHub — Database Design

## 1. Overview

EntertainmentHub uses Django ORM to manage application data through relational database models.

The application uses:

- SQLite for local development.
- Neon PostgreSQL for production.

Django ORM handles database queries, relationships, and data operations.

## 2. Database Architecture

The main database components are organized into three application areas:

| Application | Responsibility |
|---|---|
| catalog | Movies, TV series, genres, tags, collections and personal ratings |
| comments | User comments and replies |
| reviews | Movie and TV series reviews |
| Django Authentication | User accounts and authentication |

## 3. Core Database Models

### 3.1 Genre

Stores entertainment genres.

Main fields:
- name
- description

Relationship:
- Many-to-many with Movie.
- Many-to-many with TVSeries.

### 3.2 Tag

Stores descriptive tags for entertainment content.

Main field:
- name

Relationship:
- Many-to-many with Movie.
- Many-to-many with TVSeries.

### 3.3 Movie

Stores movie information.

Main fields:
- title
- release_year
- language
- director
- cast
- story
- poster
- top_super_rank

Relationships:
- Many-to-many with Genre.
- Many-to-many with Tag.
- One-to-many with CollectionItem.
- One-to-many with MovieRating.

### 3.4 TVSeries

Stores television series information.

Main fields:
- title
- release_year
- seasons
- language
- director
- cast
- story
- poster

Relationships:
- Many-to-many with Genre.
- Many-to-many with Tag.
- One-to-many with CollectionItem.

### 3.5 Collection

Stores curated entertainment collections.

Main fields:
- title
- description
- collection_type
- cover_image
- display_order
- is_featured
- created_at

Relationship:
- One-to-many with CollectionItem.

### 3.6 CollectionItem

Connects movies or TV series to collections.

Main fields:
- collection
- movie
- series
- rank

Database rules:
- Each collection item belongs to exactly one movie or TV series.
- Collection ranks must be unique within a collection.
- The same movie or series cannot be duplicated within the same collection.
- Collection items are ordered by rank.

### 3.7 MovieRating

Stores personal movie ratings submitted by users.

Main fields:
- user
- movie
- rating
- updated_at

Database rules:
- Ratings must be between 1 and 10.
- A user can have only one rating per movie.
- Users can update their existing ratings.

### 3.8 Comment

Stores user comments on movies and TV series.

Main fields:
- author
- movie
- series
- parent
- content
- created_at
- updated_at
- is_active

Database rules:
- A comment must belong to exactly one movie or TV series.
- Comments can have parent comments for replies.
- A reply must belong to the same movie or series as its parent.

### 3.9 Review

Stores reviews for movies and TV series.

Main fields:
- movie
- series
- title
- content
- rating
- created_at
- updated_at

Database rules:
- A review must belong to exactly one movie or TV series.
- The rating must be between 0 and 10.
- Each movie or TV series can have at most one associated review.

## 4. Database Relationships

The main relationships are:

| Relationship | Type |
|---|---|
| Movie – Genre | Many-to-Many |
| Movie – Tag | Many-to-Many |
| TVSeries – Genre | Many-to-Many |
| TVSeries – Tag | Many-to-Many |
| Collection – CollectionItem | One-to-Many |
| Movie – CollectionItem | One-to-Many |
| TVSeries – CollectionItem | One-to-Many |
| User – MovieRating | One-to-Many |
| Movie – MovieRating | One-to-Many |
| User – Comment | One-to-Many |
| Movie – Comment | One-to-Many |
| TVSeries – Comment | One-to-Many |
| Comment – Reply | Self-referencing relationship |
| Movie – Review | One-to-One |
| TVSeries – Review | One-to-One |

## 5. Data Integrity

The application uses Django model constraints and validation to maintain data consistency.

Examples include:

- Unique genre names.
- Unique tag names.
- Unique user and movie rating combinations.
- Unique collection ranks.
- Prevention of duplicate collection entries.
- Validation that comments and reviews belong to exactly one content type.
- Rating range validation.

## 6. Database Technology

### Local Development
SQLite is used during local development.

### Production
Neon PostgreSQL is used as the production relational database.

Django ORM provides a consistent database interaction layer across both environments.

## 7. Database Management

Database operations are managed through:

- Django ORM.
- Django migrations.
- Django Admin.
- Django authentication.

Migrations are used to apply model changes to the database schema.

## 8. Future Database Improvements

Potential improvements for future versions:

- Database indexing and query optimization.
- Additional automated database tests.
- Improved user activity tracking.
- Advanced recommendation data models.
- Expanded rating and review relationships.
- Database backup and recovery procedures.

## 9. Summary

EntertainmentHub uses a relational database architecture built around Django models.

Its database supports entertainment catalogues, classification, curated collections, personal movie ratings, comments, replies, reviews, and user authentication.
