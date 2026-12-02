from django.contrib import admin
from .models import Player, BattingStats, BowlingStats, PlayerMatchStats


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'team', 'role')
    search_fields = ('name',)


@admin.register(BattingStats)
class BattingStatsAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'runs', 'average', 'strike_rate')
    list_filter = ('season',)


@admin.register(BowlingStats)
class BowlingStatsAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'wickets', 'economy')
    list_filter = ('season',)


@admin.register(PlayerMatchStats)
class PlayerMatchStatsAdmin(admin.ModelAdmin):
    list_display = (
        'player',
        'match',
        'runs',
        'balls_faced',
        'fours',
        'sixes',
        'wickets'
    )
    search_fields = ('player__name',)
    list_filter = ('match__season',)