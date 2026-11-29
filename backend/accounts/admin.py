
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    # Columns displayed in the user list
    list_display = (
        'username',
        'email',
        'role',
        'is_active',
        'is_staff',
        'is_superuser',
        'date_joined',
    )

    # Filtering options
    list_filter = (
        'role',
        'is_active',
        'is_staff',
        'is_superuser',
    )

    # Search users by username or email
    search_fields = ('username', 'email')

    # Default ordering
    ordering = ('-date_joined',)

    # Fields displayed when editing an existing user
    fieldsets = UserAdmin.fieldsets + (
        ('DevLink Information', {
            'fields': ('role',)
        }),
    )

    # Fields displayed when creating a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('DevLink Information', {
            'fields': ('email', 'role')
        }),
    )
