from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import connection
from djongo import models

from django.conf import settings

from pymongo import MongoClient

# Models for collections
from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    class Meta:
        app_label = 'octofit_tracker'

class Activity(models.Model):
    user_email = models.EmailField()
    activity_type = models.CharField(max_length=100)
    duration = models.IntegerField()
    class Meta:
        app_label = 'octofit_tracker'

class Leaderboard(models.Model):
    team = models.CharField(max_length=100)
    points = models.IntegerField()
    class Meta:
        app_label = 'octofit_tracker'

class Workout(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    class Meta:
        app_label = 'octofit_tracker'

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        client = MongoClient('localhost', 27017)
        db = client['octofit_db']

        # Drop collections if they exist
        db.users.drop()
        db.teams.drop()
        db.activities.drop()
        db.leaderboard.drop()
        db.workouts.drop()

        # Create unique index on email for users
        db.users.create_index('email', unique=True)

        # Sample users (superheroes)
        users = [
            {"email": "ironman@marvel.com", "name": "Iron Man", "team": "marvel"},
            {"email": "captainamerica@marvel.com", "name": "Captain America", "team": "marvel"},
            {"email": "spiderman@marvel.com", "name": "Spider-Man", "team": "marvel"},
            {"email": "batman@dc.com", "name": "Batman", "team": "dc"},
            {"email": "superman@dc.com", "name": "Superman", "team": "dc"},
            {"email": "wonderwoman@dc.com", "name": "Wonder Woman", "team": "dc"},
        ]
        db.users.insert_many(users)

        # Teams
        teams = [
            {"name": "marvel"},
            {"name": "dc"},
        ]
        db.teams.insert_many(teams)

        # Activities
        activities = [
            {"user_email": "ironman@marvel.com", "activity_type": "run", "duration": 30},
            {"user_email": "batman@dc.com", "activity_type": "cycle", "duration": 45},
            {"user_email": "spiderman@marvel.com", "activity_type": "swim", "duration": 20},
        ]
        db.activities.insert_many(activities)

        # Leaderboard
        leaderboard = [
            {"team": "marvel", "points": 100},
            {"team": "dc", "points": 90},
        ]
        db.leaderboard.insert_many(leaderboard)

        # Workouts
        workouts = [
            {"name": "Pushups", "description": "Do 20 pushups"},
            {"name": "Situps", "description": "Do 30 situps"},
        ]
        db.workouts.insert_many(workouts)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))
