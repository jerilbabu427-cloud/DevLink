from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):

    class Role(models.TextChoices):
        DEVELOPER = 'DEVELOPER', 'Developer'
        PROJECT_OWNER = 'PROJECT_OWNER', 'Project Owner'
        BOTH = 'BOTH', 'Both'

    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.DEVELOPER,
    )

    def __str__(self):
        return self.username
    
