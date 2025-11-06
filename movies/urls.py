from django.urls import path
from . import views

app_name = 'movies'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('movies/', views.MovieListView.as_view(), name='movie_list'),
    path('genre/<int:genre_id>/', views.genre_detail_view, name='genre_detail'),
]