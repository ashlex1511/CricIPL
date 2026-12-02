from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('teams/', views.teams_page, name='teams'),
    path('teams/<int:team_id>/', views.team_detail, name='team_detail'),
    path('teams/<int:team_id>/players/add/', views.add_player, name='add_player'),
    path('players/<int:player_id>/edit/', views.edit_player, name='edit_player'),
    path('players/<int:player_id>/delete/', views.delete_player, name='delete_player'),
    path('players/<int:player_id>/', views.player_detail, name='player_detail'),
    path('fixtures/', views.fixtures_page, name='fixtures'),
    path('points/', views.points_page, name='points'),
    path('statistics/', views.statistics_page, name='statistics'),
    path(
    'player-vs-team/',
    views.player_vs_team,
    name='player_vs_team'
),
]