from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('games/', views.game_menu, name='game_menu'),
    path('game/<slug:slug>/', views.game_detail, name='game_detail'),
    path('article/<slug:slug>/', views.article_detail, name='article_detail'),
]