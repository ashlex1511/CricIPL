
from django.db import models
from teams.models import Team
from matches.models import Match


class Player(models.Model):
    ROLE_CHOICES = [
        ('Batter', 'Batter'),
        ('Bowler', 'Bowler'),
        ('All-rounder', 'All-rounder'),
        ('Wicket-keeper', 'Wicket-keeper'),
    ]

    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='players'
    )

    name = models.CharField(max_length=100)
    role = models.CharField(max_length=30, choices=ROLE_CHOICES)
    nationality = models.CharField(max_length=50, blank=True)
    jersey_number = models.PositiveIntegerField(null=True, blank=True)
    photo = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'players'
        ordering = ['name']

class BattingStats(models.Model):
    SEASON_CHOICES = [
        (2025, '2025'),
        (2026, '2026'),
    ]

    player = models.ForeignKey(
        Player,
        on_delete=models.CASCADE,
        related_name='batting_stats'
    )

    season = models.IntegerField(choices=SEASON_CHOICES)
    matches = models.PositiveIntegerField(default=0)
    innings = models.PositiveIntegerField(default=0)
    runs = models.PositiveIntegerField(default=0)
    highest_score = models.PositiveIntegerField(default=0)
    average = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    strike_rate = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    hundreds = models.PositiveIntegerField(default=0)
    fifties = models.PositiveIntegerField(default=0)
    fours = models.PositiveIntegerField(default=0)
    sixes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.player.name} - {self.season} Batting"

    class Meta:
        db_table = 'batting_stats'
        unique_together = ('player', 'season')

class BowlingStats(models.Model):
    SEASON_CHOICES = [
        (2025, '2025'),
        (2026, '2026'),
    ]

    player = models.ForeignKey(
        Player,
        on_delete=models.CASCADE,
        related_name='bowling_stats'
    )

    season = models.IntegerField(choices=SEASON_CHOICES)
    matches = models.PositiveIntegerField(default=0)
    innings = models.PositiveIntegerField(default=0)
    overs = models.DecimalField(max_digits=6, decimal_places=1, default=0)
    wickets = models.PositiveIntegerField(default=0)
    runs_conceded = models.PositiveIntegerField(default=0)
    economy = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    best_bowling = models.CharField(max_length=20, blank=True)
    average = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    strike_rate = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    four_wickets = models.PositiveIntegerField(default=0)
    five_wickets = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.player.name} - {self.season} Bowling"

    class Meta:
        db_table = 'bowling_stats'
        unique_together = ('player', 'season')
class PlayerMatchStats(models.Model):
    match = models.ForeignKey(
        'matches.Match',
        on_delete=models.CASCADE,
        related_name='player_stats'
    )

    player = models.ForeignKey(
        Player,
        on_delete=models.CASCADE,
        related_name='match_stats'
    )

    runs = models.PositiveIntegerField(default=0)
    balls_faced = models.PositiveIntegerField(default=0)
    fours = models.PositiveIntegerField(default=0)
    sixes = models.PositiveIntegerField(default=0)

    overs_bowled = models.DecimalField(
        max_digits=5, decimal_places=1, default=0
    )
    runs_conceded = models.PositiveIntegerField(default=0)
    wickets = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.player.name} - Match {self.match.match_number}"

    class Meta:
        db_table = 'player_match_stats'
        unique_together = ('match', 'player')

