
from django.contrib import admin
from .models import Project, ProjectRequirement


class ProjectRequirementInline(admin.TabularInline):
    model = ProjectRequirement
    extra = 1
    filter_horizontal = ('required_skills',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'owner',
        'status',
        'deadline',
        'created_at'
    )

    list_filter = ('status',)
    search_fields = ('title', 'owner__username')
    inlines = [ProjectRequirementInline]


@admin.register(ProjectRequirement)
class ProjectRequirementAdmin(admin.ModelAdmin):
    list_display = (
        'project',
        'role',
        'members_needed'
    )

    list_filter = ('role',)
