
from django.db import transaction
from rest_framework import serializers

from .models import Project, ProjectRequirement, ProjectApplication
from profiles.models import Skill, DeveloperRole
from profiles.serializers import DeveloperDirectorySerializer


class ProjectRequirementCreateSerializer(serializers.ModelSerializer):

    role_id = serializers.PrimaryKeyRelatedField(
        queryset=DeveloperRole.objects.all(),
        source='role'
    )

    skill_ids = serializers.PrimaryKeyRelatedField(
        queryset=Skill.objects.all(),
        many=True,
        source='required_skills',
        required=False
    )

    class Meta:
        model = ProjectRequirement
        fields = [
            'role_id',
            'skill_ids',
            'members_needed',
            'description'
        ]


class ProjectCreateSerializer(serializers.ModelSerializer):

    requirements = ProjectRequirementCreateSerializer(
        many=True,
        write_only=True
    )

    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'description',
            'status',
            'deadline',
            'requirements'
        ]
        read_only_fields = ['id']

    @transaction.atomic
    def create(self, validated_data):

        requirements_data = validated_data.pop('requirements')

        project = Project.objects.create(**validated_data)

        for requirement_data in requirements_data:

            skills = requirement_data.pop(
                'required_skills', []
            )

            requirement = ProjectRequirement.objects.create(
                project=project,
                **requirement_data
            )

            requirement.required_skills.set(skills)

        return project


class ProjectRequirementDetailSerializer(
    serializers.ModelSerializer
):

    role = serializers.StringRelatedField()
    required_skills = serializers.StringRelatedField(
        many=True
    )

    class Meta:
        model = ProjectRequirement
        fields = [
            'id',
            'role',
            'required_skills',
            'members_needed',
            'description'
        ]


class ProjectDetailSerializer(serializers.ModelSerializer):

    owner = serializers.CharField(
        source='owner.username',
        read_only=True
    )

    requirements = ProjectRequirementDetailSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Project
        fields = [
            'id',
            'owner',
            'title',
            'description',
            'status',
            'deadline',
            'requirements',
            'created_at',
            'updated_at'
        ]



class ProjectUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = [
            'title',
            'description',
            'status',
            'deadline'
        ]


class ProjectApplicationCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProjectApplication
        fields = ['cover_letter']


class DeveloperApplicationSerializer(serializers.ModelSerializer):

    project_id = serializers.IntegerField(
        source='requirement.project.id',
        read_only=True
    )

    project_title = serializers.CharField(
        source='requirement.project.title',
        read_only=True
    )

    role = serializers.CharField(
        source='requirement.role.name',
        read_only=True
    )

    class Meta:
        model = ProjectApplication
        fields = [
            'id',
            'project_id',
            'project_title',
            'role',
            'cover_letter',
            'status',
            'applied_at',
            'updated_at'
        ]


class OwnerApplicationSerializer(serializers.ModelSerializer):

    developer = DeveloperDirectorySerializer(
        source='applicant.profile',
        read_only=True
    )

    role = serializers.CharField(
        source='requirement.role.name',
        read_only=True
    )

    class Meta:
        model = ProjectApplication
        fields = [
            'id',
            'developer',
            'role',
            'cover_letter',
            'status',
            'applied_at'
        ]
