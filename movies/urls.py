from django.urls import path
from . import views

app_name = 'movies'

urlpatterns = [
    path('', views.movie_list, name='list'),
    path('series/', views.series_list, name='series'),
    path('category/<slug:slug>/', views.category_detail, name='category'),
    path('search/', views.search, name='search'),
    path('<slug:slug>/', views.movie_detail, name='detail'),
    path('<slug:slug>/watch/', views.watch_movie, name='watch'),
    path('<slug:slug>/review/', views.add_review, name='add_review'),
    path('<int:movie_id>/favorite/', views.toggle_favorite, name='toggle_favorite'),
]
