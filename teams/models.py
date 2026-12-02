
from django.db import models


class Team(models.Model):
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=10, unique=True)
    logo = models.CharField(max_length=255, blank=True)
    home_ground = models.CharField(max_length=150, blank=True)
    city = models.CharField(max_length=100, blank=True)
    coach = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'teams'
        ordering = ['name']
