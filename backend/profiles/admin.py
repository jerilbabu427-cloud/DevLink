
from django.contrib import admin
from .models import Profile, Skill, DeveloperRole, OwnerProfile


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name',)


@admin.register(DeveloperRole)
class DeveloperRoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'location',
        'years_of_experience',
        'availability',
        'updated_at'
    )
    list_filter = ('availability',)
    search_fields = ('user__username', 'user__email', 'location')
    filter_horizontal = ('skills', 'roles')

@admin.register(OwnerProfile)
class OwnerProfileAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'user',
        'organization_name',
        'location',
        'created_at'
    )

    search_fields = (
        'full_name',
        'user__username',
        'organization_name'
    )