
from django.db import models
from teams.models import Team


class Match(models.Model):
    SEASON_CHOICES = [
        (2025, '2025'),
        (2026, '2026'),
    ]

    STATUS_CHOICES = [
        ('Upcoming', 'Upcoming'),
        ('Completed', 'Completed'),
    ]

    season = models.IntegerField(choices=SEASON_CHOICES)
    match_number = models.PositiveIntegerField()

    date = models.DateField()
    venue = models.CharField(max_length=150)

    team1 = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='home_matches'
    )

    team2 = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='away_matches'
    )

    winner = models.ForeignKey(
        Team,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='won_matches'
    )

    team1_score = models.CharField(max_length=30, blank=True)
    team2_score = models.CharField(max_length=30, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Upcoming'
    )

    result_summary = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.team1} vs {self.team2} - {self.season}"

    class Meta:
        db_table = 'matches'
        ordering = ['date']
        unique_together = ('season', 'match_number')

class PointsTable(models.Model):
    SEASON_CHOICES = [
        (2025, '2025'),
        (2026, '2026'),
    ]

    season = models.IntegerField(choices=SEASON_CHOICES)

    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='points_records'
    )

    matches_played = models.PositiveIntegerField(default=0)
    wins = models.PositiveIntegerField(default=0)
    losses = models.PositiveIntegerField(default=0)
    no_results = models.PositiveIntegerField(default=0)
    points = models.PositiveIntegerField(default=0)
    net_run_rate = models.DecimalField(
        max_digits=6,
        decimal_places=3,
        default=0
    )

    def __str__(self):
        return f"{self.team.name} - {self.season}"

    class Meta:
        db_table = 'points_table'
        ordering = ['season', '-points', '-net_run_rate']
        unique_together = ('season', 'team')

