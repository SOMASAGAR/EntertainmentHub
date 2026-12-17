from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('my-top-super-list/', views.top_super_list, name='top_super_list'),
    path('search/', views.search, name='search'),
]
