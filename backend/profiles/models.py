
from django.db import models
from django.conf import settings

class DeveloperRole(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Skill(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Profile(models.Model):

    class Availability(models.TextChoices):
        OPEN = 'OPEN', 'Open to Opportunities'
        BUSY = 'BUSY', 'Currently Busy'
        UNAVAILABLE = 'UNAVAILABLE', 'Not Available'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    bio = models.TextField(blank=True)

    location = models.CharField(
        max_length=150,
        blank=True
    )

    github_url = models.URLField(blank=True)

    linkedin_url = models.URLField(blank=True)

    portfolio_url = models.URLField(blank=True)

    years_of_experience = models.PositiveSmallIntegerField(
        default=0
    )

    availability = models.CharField(
        max_length=20,
        choices=Availability.choices,
        default=Availability.OPEN
    )

    skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name='profiles'
    )

    roles = models.ManyToManyField(
    DeveloperRole,
    blank=True,
    related_name='profiles'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


class OwnerProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owner_profile'
    )

    full_name = models.CharField(max_length=150)

    bio = models.TextField(blank=True)

    location = models.CharField(max_length=150, blank=True)

    # Optional for individual project owners
    organization_name = models.CharField(
        max_length=200,
        blank=True
    )

    website = models.URLField(blank=True)

    linkedin_url = models.URLField(blank=True)

    github_url = models.URLField(blank=True)

    years_of_experience = models.PositiveSmallIntegerField(
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} - Owner Profile"

