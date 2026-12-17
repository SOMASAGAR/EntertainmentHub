from django.shortcuts import render
from .models import Review


def review_list(request):

    reviews = Review.objects.select_related(
        'movie',
        'series'
    ).all()

    context = {
        'reviews': reviews,
    }

    return render(
        request,
        'reviews/review_list.html',
        context
    )