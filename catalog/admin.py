from django.contrib import admin
from .models import (
    Genre,
    Tag,
    Movie,
    TVSeries,
    Collection,
    CollectionItem,
)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'release_year',
        'language',
        'director',
        'top_super_rank'
    )
    search_fields = ('title', 'director', 'cast')
    list_filter = ('release_year', 'language')
    filter_horizontal = ('genres', 'tags')


@admin.register(TVSeries)
class TVSeriesAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'release_year',
        'language',
        'director'
    )
    search_fields = ('title', 'director', 'cast')
    list_filter = ('release_year', 'language')
    filter_horizontal = ('genres', 'tags')


class CollectionItemInline(admin.TabularInline):
    model = CollectionItem
    extra = 1
    autocomplete_fields = ('movie', 'series')
    ordering = ('rank',)


@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'collection_type',
        'display_order',
        'is_featured'
    )
    list_filter = ('collection_type', 'is_featured')
    search_fields = ('title',)
    inlines = [CollectionItemInline]


@admin.register(CollectionItem)
class CollectionItemAdmin(admin.ModelAdmin):
    list_display = (
        'collection',
        'rank',
        'movie',
        'series'
    )
    list_filter = ('collection',)
    search_fields = (
        'collection__title',
        'movie__title',
        'series__title'
    )
    ordering = ('collection', 'rank')