
from django.db import models
from django.conf import settings
from profiles.models import Skill, DeveloperRole


class Project(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DRAFT', 'Draft'
        RECRUITING = 'RECRUITING', 'Recruiting'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_projects'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.RECRUITING
    )

    deadline = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class ProjectRequirement(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='requirements'
    )

    role = models.ForeignKey(
        DeveloperRole,
        on_delete=models.PROTECT,
        related_name='project_requirements'
    )

    required_skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name='project_requirements'
    )

    members_needed = models.PositiveSmallIntegerField(default=1)

    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.role.name} - {self.project.title}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['project', 'role'],
                name='unique_role_per_project'
            )
        ]


class ProjectApplication(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        REJECTED = 'REJECTED', 'Rejected'
        WITHDRAWN = 'WITHDRAWN', 'Withdrawn'

    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='project_applications'
    )

    requirement = models.ForeignKey(
        ProjectRequirement,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    cover_letter = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['applicant', 'requirement'],
                name='unique_application_per_requirement'
            )
        ]

    def __str__(self):
        return (
            f"{self.applicant.username} - "
            f"{self.requirement.role.name}"
        )


class TeamMember(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='team_memberships'
    )

    requirement = models.ForeignKey(
        ProjectRequirement,
        on_delete=models.CASCADE,
        related_name='team_members'
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'requirement'],
                name='unique_team_member_per_requirement'
            )
        ]

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.requirement.role.name}"
        )

