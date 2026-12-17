from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'movie', 'series', 'rating', 'created_at')
    search_fields = ('title', 'content')
    list_filter = ('rating', 'created_at')