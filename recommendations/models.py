from django.db import models
from django.core.exceptions import ValidationError
from django.db.models import Q


class Recommendation(models.Model):

    movie = models.ForeignKey(
        'catalog.Movie',
        on_delete=models.CASCADE,
        related_name='recommendations',
        null=True,
        blank=True
    )

    series = models.ForeignKey(
        'catalog.TVSeries',
        on_delete=models.CASCADE,
        related_name='recommendations',
        null=True,
        blank=True
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    is_featured = models.BooleanField(default=False)

    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        super().clean()

        if bool(self.movie_id) == bool(self.series_id):
            raise ValidationError(
                "A recommendation must belong to either a movie "
                "or a TV series."
            )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['display_order', '-created_at']

        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(movie__isnull=False, series__isnull=True) |
                    Q(movie__isnull=True, series__isnull=False)
                ),
                name='recommendation_movie_or_series_required'
            )
        ]