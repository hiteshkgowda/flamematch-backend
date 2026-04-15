from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=18)
    birthdate = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='other')
    bio = models.TextField(max_length=500, blank=True)
    prompt_question = models.CharField(max_length=200, blank=True)
    prompt_answer = models.CharField(max_length=300, blank=True)
    interests = models.JSONField(default=list, blank=True)
    photo_urls = models.JSONField(default=list, blank=True)
    location = models.CharField(max_length=100, blank=True)
    instagram_url = models.CharField(max_length=200, blank=True)
    spotify_url = models.CharField(max_length=200, blank=True)

    # Preferences
    preferred_gender = models.CharField(max_length=10, choices=GENDER_CHOICES + [('any', 'Any')], default='any')
    min_age_pref = models.IntegerField(default=18)
    max_age_pref = models.IntegerField(default=50)

    # Status flags
    is_dummy = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)
    is_incognito = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)

    # Super likes
    super_likes_remaining = models.IntegerField(default=3)
    super_likes_reset_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.user.username})"
