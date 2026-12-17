from django.urls import path
from . import views

urlpatterns = [
    path(
        'add/<str:content_type>/<int:pk>/',
        views.add_comment,
        name='add_comment'
    ),
]