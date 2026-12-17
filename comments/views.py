from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from catalog.models import Movie, TVSeries
from .models import Comment
from .forms import CommentForm


@login_required
@require_POST
def add_comment(request, content_type, pk):

    comment = Comment(author=request.user)

    if content_type == 'movie':
        comment.movie = get_object_or_404(Movie, pk=pk)

    elif content_type == 'series':
        comment.series = get_object_or_404(TVSeries, pk=pk)

    else:
        return redirect('home')

    form = CommentForm(request.POST, instance=comment)

    if form.is_valid():
        form.save()

    if content_type == 'movie':
        return redirect('movie_detail', pk=pk)

    return redirect('series_detail', pk=pk)