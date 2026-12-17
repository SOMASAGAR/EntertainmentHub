from django.shortcuts import render
from django.db.models import Q

from catalog.models import Movie, TVSeries, Genre, Collection


def home(request):
    trending_movies = Movie.objects.all().order_by('-release_year')[:7]

    top_super_movies = Movie.objects.filter(
        top_super_rank__isnull=False
    ).order_by('top_super_rank')

    genres = Genre.objects.all().order_by('name')

    collections = Collection.objects.prefetch_related(
        'items__movie',
        'items__series'
    ).order_by('display_order', 'id')

    context = {
        'trending_movies': trending_movies,
        'top_super_movies': top_super_movies,
        'genres': genres,
        'collections': collections,
    }

    return render(request, 'core/home.html', context)


def top_super_list(request):
    top_super_movies = Movie.objects.filter(
        top_super_rank__isnull=False
    ).order_by('top_super_rank')

    context = {
        'top_super_movies': top_super_movies,
    }

    return render(request, 'core/top_super_list.html', context)


def search(request):
    query = request.GET.get('q', '').strip()

    movies = Movie.objects.none()
    series = TVSeries.objects.none()

    if query:
        search_filter = (
            Q(title__icontains=query) |
            Q(director__icontains=query) |
            Q(cast__icontains=query) |
            Q(story__icontains=query) |
            Q(language__icontains=query) |
            Q(genres__name__icontains=query) |
            Q(tags__name__icontains=query)
        )

        movies = Movie.objects.filter(
            search_filter
        ).distinct().order_by('-release_year')

        series = TVSeries.objects.filter(
            search_filter
        ).distinct().order_by('-release_year')

    context = {
        'query': query,
        'movies': movies,
        'series': series,
    }

    return render(request, 'core/search_results.html', context)