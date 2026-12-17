from django.urls import path
from . import views

urlpatterns = [

    # Movie Catalogue
    path('', views.movie_list, name='movie_list'),
    path('<int:pk>/', views.movie_detail, name='movie_detail'),

    # TV Series Catalogue
    path('series/', views.series_list, name='series_list'),
    path('series/<int:pk>/', views.series_detail, name='series_detail'),

    # Genre Directory
    path('genres/', views.genre_list, name='genre_list'),
    path('genres/<int:pk>/', views.genre_detail, name='genre_detail'),
    
    # Tag Directory
    path('tags/', views.tag_list, name='tag_list'),
    path('tags/<int:pk>/', views.tag_detail, name='tag_detail'),
    
   # Personal Collections
   path('collections/', views.collection_list, name='collection_list'),
   path('collections/<int:pk>/', views.collection_detail, name='collection_detail'),

]