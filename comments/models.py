from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db.models import Q


class Comment(models.Model):

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    movie = models.ForeignKey(
        'catalog.Movie',
        on_delete=models.CASCADE,
        related_name='comments',
        null=True,
        blank=True
    )

    series = models.ForeignKey(
        'catalog.TVSeries',
        on_delete=models.CASCADE,
        related_name='comments',
        null=True,
        blank=True
    )

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='replies',
        null=True,
        blank=True
    )

    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    def clean(self):
        super().clean()

        # A comment must belong to exactly one title.
        if bool(self.movie_id) == bool(self.series_id):
            raise ValidationError(
                "A comment must belong to either a movie or a TV series."
            )

        # A reply must belong to the same title as its parent.
        if self.parent_id:
            if self.pk and self.parent_id == self.pk:
                raise ValidationError(
                    "A comment cannot be its own parent."
                )

            if (
                self.parent.movie_id != self.movie_id
                or self.parent.series_id != self.series_id
            ):
                raise ValidationError(
                    "A reply must belong to the same movie or series "
                    "as its parent comment."
                )

    def __str__(self):
        return f'Comment by {self.author}'

    class Meta:
        ordering = ['created_at']

        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(movie__isnull=False, series__isnull=True) |
                    Q(movie__isnull=True, series__isnull=False)
                ),
                name='comment_movie_or_series_required'
            )
        ]