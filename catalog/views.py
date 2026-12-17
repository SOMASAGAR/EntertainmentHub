from django.shortcuts import render, get_object_or_404, redirect

from .models import (
    Movie,
    TVSeries,
    Genre,
    Tag,
    Collection,
    CollectionItem,
    MovieRating,
)

from reviews.models import Review
from comments.forms import CommentForm
from comments.models import Comment


# =====================================
# 1. MOVIE LIST
# =====================================

def movie_list(request):

    movies = Movie.objects.all().order_by('-release_year')

    genres = Genre.objects.all().order_by('name')
    tags = Tag.objects.all().order_by('name')

    selected_genre = request.GET.get('genre', '')
    selected_tag = request.GET.get('tag', '')

    if selected_genre.isdigit():
        movies = movies.filter(genres__id=int(selected_genre))

    if selected_tag.isdigit():
        movies = movies.filter(tags__id=int(selected_tag))

    movies = movies.distinct()

    context = {
        'movies': movies,
        'genres': genres,
        'tags': tags,
        'selected_genre': selected_genre,
        'selected_tag': selected_tag,
    }

    return render(request, 'catalog/movie_list.html', context)


# =====================================
# 2. MOVIE DETAIL + PERSONAL RATING
# =====================================

def movie_detail(request, pk):

    movie = get_object_or_404(Movie, pk=pk)

    review = Review.objects.filter(movie=movie).first()

    # Save or update personal rating
    if request.method == 'POST' and 'submit_rating' in request.POST:

        if not request.user.is_authenticated:
            return redirect('accounts:login')

        rating_value = request.POST.get('rating', '')

        try:
            rating_value = int(rating_value)

            if not 1 <= rating_value <= 10:
                raise ValueError

        except (ValueError, TypeError):

            personal_rating = MovieRating.objects.filter(
                user=request.user,
                movie=movie
            ).first()

            comments = Comment.objects.filter(
                movie=movie,
                is_active=True,
                parent__isnull=True
            ).select_related('author')

            context = {
                'movie': movie,
                'review': review,
                'personal_rating': personal_rating,
                'rating_choices': range(1, 11),
                'rating_error': 'Please select a rating between 1 and 10.',
                'comments': comments,
                'comment_form': CommentForm(),
            }

            return render(
                request,
                'catalog/movie_detail.html',
                context
            )

        MovieRating.objects.update_or_create(
            user=request.user,
            movie=movie,
            defaults={
                'rating': rating_value
            }
        )

        return redirect('movie_detail', pk=movie.pk)

    # Retrieve current user's personal rating
    personal_rating = None

    if request.user.is_authenticated:

        personal_rating = MovieRating.objects.filter(
            user=request.user,
            movie=movie
        ).first()

    # Retrieve comments
    comments = Comment.objects.filter(
        movie=movie,
        is_active=True,
        parent__isnull=True
    ).select_related('author')

    context = {
        'movie': movie,
        'review': review,
        'personal_rating': personal_rating,
        'rating_choices': range(1, 11),
        'comments': comments,
        'comment_form': CommentForm(),
    }

    return render(
        request,
        'catalog/movie_detail.html',
        context
    )


# =====================================
# 3. TV SERIES DETAIL
# =====================================

def series_detail(request, pk):

    tv_series = get_object_or_404(TVSeries, pk=pk)

    review = Review.objects.filter(series=tv_series).first()

    comments = Comment.objects.filter(
        series=tv_series,
        is_active=True,
        parent__isnull=True
    ).select_related('author')

    context = {
        'series': tv_series,
        'review': review,
        'comments': comments,
        'comment_form': CommentForm(),
    }

    return render(
        request,
        'catalog/series_detail.html',
        context
    )


# =====================================
# 4. TV SERIES LIST
# =====================================

def series_list(request):

    series = TVSeries.objects.all().order_by('-release_year')

    genres = Genre.objects.all().order_by('name')
    tags = Tag.objects.all().order_by('name')

    selected_genre = request.GET.get('genre', '')
    selected_tag = request.GET.get('tag', '')

    if selected_genre.isdigit():
        series = series.filter(genres__id=int(selected_genre))

    if selected_tag.isdigit():
        series = series.filter(tags__id=int(selected_tag))

    series = series.distinct()

    context = {
        'series': series,
        'genres': genres,
        'tags': tags,
        'selected_genre': selected_genre,
        'selected_tag': selected_tag,
    }

    return render(
        request,
        'catalog/series_list.html',
        context
    )


# =====================================
# 5. GENRE LIST
# =====================================

def genre_list(request):

    genres = Genre.objects.all().order_by('name')

    context = {
        'genres': genres,
    }

    return render(
        request,
        'catalog/genre_list.html',
        context
    )


# =====================================
# 6. GENRE DETAIL
# =====================================

def genre_detail(request, pk):

    genre = get_object_or_404(Genre, pk=pk)

    movies = genre.movies.all().order_by('-release_year')
    series = genre.series.all().order_by('-release_year')

    context = {
        'genre': genre,
        'movies': movies,
        'series': series,
    }

    return render(
        request,
        'catalog/genre_detail.html',
        context
    )


# =====================================
# 7. TAG LIST
# =====================================

def tag_list(request):

    tags = Tag.objects.all().order_by('name')

    context = {
        'tags': tags,
    }

    return render(
        request,
        'catalog/tag_list.html',
        context
    )


# =====================================
# 8. TAG DETAIL
# =====================================

def tag_detail(request, pk):

    tag = get_object_or_404(Tag, pk=pk)

    movies = tag.movies.all().order_by('-release_year')
    series = tag.series.all().order_by('-release_year')

    context = {
        'tag': tag,
        'movies': movies,
        'series': series,
    }

    return render(
        request,
        'catalog/tag_detail.html',
        context
    )


# =====================================
# 9. PERSONAL COLLECTION DETAIL
# =====================================

def collection_detail(request, pk):

    collection = get_object_or_404(
        Collection,
        pk=pk
    )

    items = CollectionItem.objects.filter(
        collection=collection,
        rank__lte=10
    ).select_related(
        'movie',
        'series'
    ).order_by('rank')

    context = {
        'collection': collection,
        'items': items,
    }

    return render(
        request,
        'catalog/collection_detail.html',
        context
    )


# =====================================
# 10. PERSONAL COLLECTION DIRECTORY
# =====================================

def collection_list(request):

    collections = Collection.objects.prefetch_related(
        'items__movie',
        'items__series'
    ).all()

    context = {
        'collections': collections,
    }

    return render(
        request,
        'catalog/collection_list.html',
        context
    )