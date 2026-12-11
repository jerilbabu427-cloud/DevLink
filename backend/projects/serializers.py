
from django.db import transaction
from rest_framework import serializers

from .models import Project, ProjectRequirement, ProjectApplication
from profiles.models import Skill, DeveloperRole
from profiles.serializers import DeveloperDirectorySerializer
from profiles.models import Profile
from .matching import calculate_match_score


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

    rank = serializers.SerializerMethodField()
    match_percentage = serializers.SerializerMethodField()
    match_details = serializers.SerializerMethodField()

    class Meta:
        model = ProjectApplication
        fields = [
            'id',
            'rank',
            'developer',
            'role',
            'match_percentage',
            'match_details',
            'cover_letter',
            'status',
            'applied_at'
        ]

    def get_rank(self, obj):
        return getattr(obj, 'match_rank', None)

    def get_match_percentage(self, obj):
        result = getattr(obj, 'match_result', None)

        if result is None:
            return None

        return result['match_percentage']

    def get_match_details(self, obj):
        result = getattr(obj, 'match_result', None)

        if result is None:
            return None

        return {
            'skill_match': result['skill_match'],
            'role_match': result['role_match'],
            'availability': result['availability'],
            'experience': result['experience']
        }



class ProjectRecommendationSerializer(ProjectDetailSerializer):

    match_percentage = serializers.SerializerMethodField()

    class Meta(ProjectDetailSerializer.Meta):
        fields = ProjectDetailSerializer.Meta.fields + [
            'match_percentage'
        ]

    def get_match_percentage(self, project):

        request = self.context.get('request')

        # Matching is intended for developer accounts
        if not request or request.user.role not in ['DEVELOPER', 'BOTH']:
            return None

        try:
            profile = Profile.objects.get(user=request.user)
        except Profile.DoesNotExist:
            return None

        # Scores are relevant only for recruiting projects
        if project.status != Project.Status.RECRUITING:
            return None

        available_requirements = [
            requirement
            for requirement in project.requirements.all()
            if requirement.team_members.count() < requirement.members_needed
        ]

        if not available_requirements:
            return None

        scores = [
            calculate_match_score(profile, requirement)['match_percentage']
            for requirement in available_requirements
        ]

        # Return the developer's best available role match
        return max(scores)
