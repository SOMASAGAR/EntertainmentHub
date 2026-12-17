from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


# =====================================
# 1. GENRE MODEL
# =====================================

class Genre(models.Model):

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# =====================================
# 2. TAG MODEL
# =====================================

class Tag(models.Model):

    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


# =====================================
# 3. MOVIE MODEL
# =====================================

class Movie(models.Model):

    title = models.CharField(max_length=200)
    release_year = models.PositiveIntegerField()
    language = models.CharField(max_length=100)
    director = models.CharField(max_length=150)
    cast = models.TextField()
    story = models.TextField()

    top_super_rank = models.PositiveIntegerField(
        null=True,
        blank=True,
        unique=True
    )

    poster = models.ImageField(
        upload_to='posters/movies/',
        blank=True,
        null=True
    )

    genres = models.ManyToManyField(
        Genre,
        related_name='movies'
    )

    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='movies'
    )

    def __str__(self):
        return self.title


# =====================================
# 4. TV SERIES MODEL
# =====================================

class TVSeries(models.Model):

    title = models.CharField(max_length=200)
    release_year = models.PositiveIntegerField()
    seasons = models.PositiveIntegerField(default=1)
    language = models.CharField(max_length=100)
    director = models.CharField(max_length=150)
    cast = models.TextField()
    story = models.TextField()

    poster = models.ImageField(
        upload_to='posters/series/',
        blank=True,
        null=True
    )

    genres = models.ManyToManyField(
        Genre,
        related_name='series'
    )

    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='series'
    )

    def __str__(self):
        return self.title


# =====================================
# 5. PERSONAL COLLECTION MODEL
# =====================================

class Collection(models.Model):

    COLLECTION_TYPES = [
        ('movie', 'Movies'),
        ('series', 'TV Series'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    collection_type = models.CharField(
        max_length=20,
        choices=COLLECTION_TYPES
    )

    cover_image = models.ImageField(
        upload_to='collections/',
        blank=True,
        null=True
    )

    display_order = models.PositiveIntegerField(default=0)

    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['display_order', 'title']


# =====================================
# 6. COLLECTION ITEM MODEL
# =====================================

class CollectionItem(models.Model):

    collection = models.ForeignKey(
        Collection,
        on_delete=models.CASCADE,
        related_name='items'
    )

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='collection_items'
    )

    series = models.ForeignKey(
        TVSeries,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='collection_items'
    )

    rank = models.PositiveIntegerField()

    class Meta:
        ordering = ['rank']

        constraints = [
            models.UniqueConstraint(
                fields=['collection', 'rank'],
                name='unique_collection_rank'
            ),

            models.UniqueConstraint(
                fields=['collection', 'movie'],
                name='unique_collection_movie'
            ),

            models.UniqueConstraint(
                fields=['collection', 'series'],
                name='unique_collection_series'
            ),

            models.CheckConstraint(
                condition=(
                    models.Q(movie__isnull=False, series__isnull=True) |
                    models.Q(movie__isnull=True, series__isnull=False)
                ),
                name='collection_item_exactly_one_content'
            ),
        ]

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.rank < 1:
            raise ValidationError({
                'rank': 'Rank must start from 1.'
            })

        if self.collection_id:

            if self.collection.collection_type == 'movie':

                if not self.movie_id or self.series_id:
                    raise ValidationError(
                        'A Movies collection can contain Movies only.'
                    )

            elif self.collection.collection_type == 'series':

                if not self.series_id or self.movie_id:
                    raise ValidationError(
                        'A TV Series collection can contain TV Series only.'
                    )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        content = self.movie or self.series
        return f'{self.collection.title} - Rank {self.rank}: {content}'


# =====================================
# 7. PERSONAL MOVIE RATING MODEL
# =====================================

class MovieRating(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='movie_ratings'
    )

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='personal_ratings'
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(10)
        ]
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'movie'],
                name='unique_user_movie_rating'
            )
        ]

    def __str__(self):
        return f'{self.user} - {self.movie.title}: {self.rating}/10'