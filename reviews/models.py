from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from django.db.models import Q


class Review(models.Model):

    movie = models.OneToOneField(
        'catalog.Movie',
        on_delete=models.CASCADE,
        related_name='review',
        null=True,
        blank=True
    )

    series = models.OneToOneField(
        'catalog.TVSeries',
        on_delete=models.CASCADE,
        related_name='review',
        null=True,
        blank=True
    )

    title = models.CharField(max_length=200)

    content = models.TextField()

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10)
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()

        if bool(self.movie_id) == bool(self.series_id):
            raise ValidationError(
                "A review must belong to either a movie or a TV series."
            )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(movie__isnull=False, series__isnull=True) |
                    Q(movie__isnull=True, series__isnull=False)
                ),
                name='review_movie_or_series_required'
            ),

            models.CheckConstraint(
                condition=Q(rating__gte=0) & Q(rating__lte=10),
                name='review_rating_between_0_and_10'
            )
        ]