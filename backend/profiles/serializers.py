
from rest_framework import serializers
from .models import Profile, Skill, DeveloperRole, OwnerProfile


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name']


class DeveloperRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeveloperRole
        fields = ['id', 'name']


class ProfileSerializer(serializers.ModelSerializer):

    # Display selected skills with their names
    skills = SkillSerializer(many=True, read_only=True)

    # Accept skill IDs when creating or updating
    skill_ids = serializers.PrimaryKeyRelatedField(
        queryset=Skill.objects.all(),
        many=True,
        write_only=True,
        source='skills',
        required=False
    )

    # Display selected developer roles with their names
    roles = DeveloperRoleSerializer(many=True, read_only=True)

    # Accept role IDs when creating or updating
    role_ids = serializers.PrimaryKeyRelatedField(
        queryset=DeveloperRole.objects.all(),
        many=True,
        write_only=True,
        source='roles',
        required=False
    )

    class Meta:
        model = Profile
        fields = [
            'id',
            'bio',
            'location',
            'github_url',
            'linkedin_url',
            'portfolio_url',
            'years_of_experience',
            'availability',
            'skills',
            'skill_ids',
            'roles',
            'role_ids',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']



class DeveloperDirectorySerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source='user.username',
        read_only=True
    )

    first_name = serializers.CharField(
        source='user.first_name',
        read_only=True
    )

    last_name = serializers.CharField(
        source='user.last_name',
        read_only=True
    )

    skills = SkillSerializer(many=True, read_only=True)
    roles = DeveloperRoleSerializer(many=True, read_only=True)

    class Meta:
        model = Profile
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'bio',
            'location',
            'github_url',
            'linkedin_url',
            'portfolio_url',
            'years_of_experience',
            'availability',
            'skills',
            'roles'
        ]


class OwnerProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = OwnerProfile
        fields = [
            'id',
            'full_name',
            'bio',
            'location',
            'organization_name',
            'website',
            'linkedin_url',
            'github_url',
            'years_of_experience',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
