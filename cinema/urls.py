from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('movies/<str:genre>/', views.movies_by_genre, name='movies_by_genre'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
]