
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db import IntegrityError, transaction
from .serializers import ProjectRecommendationSerializer
from .matching import calculate_match_score

from .models import Project,ProjectApplication, ProjectRequirement, TeamMember
from profiles.models import OwnerProfile, Profile
from .serializers import (
    OwnerApplicationSerializer,
    ProjectCreateSerializer,
    ProjectDetailSerializer,
    ProjectUpdateSerializer,
    ProjectApplicationCreateSerializer,
    DeveloperApplicationSerializer,
)


class ProjectListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    # List projects
    
    def get(self, request):

        projects = Project.objects.exclude(
            status__in=[
                Project.Status.DRAFT,
                Project.Status.CANCELLED
            ]
        ).prefetch_related(
            'requirements__role',
            'requirements__required_skills',
            'requirements__team_members'
        )

        serializer = ProjectRecommendationSerializer(
            projects,
            many=True,
            context={'request': request}
        )

        return Response(serializer.data)


    # Create a project
    def post(self, request):

        if request.user.role not in ['PROJECT_OWNER', 'BOTH']:
            return Response(
                {'message': 'Only project owners can create projects.'},
                status=status.HTTP_403_FORBIDDEN
            )

        if not OwnerProfile.objects.filter(user=request.user).exists():
            return Response(
                {
                    'message': 'Please complete your owner profile before creating a project.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )            

        serializer = ProjectCreateSerializer(data=request.data)

        if serializer.is_valid():
            project = serializer.save(owner=request.user)

            response_serializer = ProjectDetailSerializer(project)

            return Response(
                response_serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



class ProjectDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    # Retrieve project while enforcing visibility rules
    def get_object(self):

        from django.db.models import Q

        visible_projects = Project.objects.filter(
            Q(owner=self.request.user) |
            ~Q(status__in=[
                Project.Status.DRAFT,
                Project.Status.CANCELLED
            ])
        )

        return get_object_or_404(
            visible_projects
            .select_related('owner')
            .prefetch_related(
                'requirements__role',
                'requirements__required_skills',
                'requirements__team_members'
            ),
            pk=self.kwargs['pk']
        )

    # View project details with developer match percentage
    def get(self, request, pk=None):

        project = self.get_object()

        serializer = ProjectRecommendationSerializer(
            project,
            context={'request': request}
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # Update project information
    def patch(self, request, pk):

        project = self.get_object()

        if project.owner != request.user:
            return Response(
                {
                    'message': 'You cannot update another user\'s project.'
                },
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ProjectUpdateSerializer(
            project,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            response_serializer = ProjectDetailSerializer(project)

            return Response(
                response_serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # Delete project
    def delete(self, request, pk):

        project = self.get_object()

        if project.owner != request.user:
            return Response(
                {
                    'message': 'You cannot delete another user\'s project.'
                },
                status=status.HTTP_403_FORBIDDEN
            )

        project.delete()

        return Response(
            {'message': 'Project deleted successfully.'},
            status=status.HTTP_200_OK
        )


class ApplyToRequirementAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, requirement_id):

        # 1. Only developers can apply
        if request.user.role not in ['DEVELOPER', 'BOTH']:
            return Response(
                {'message': 'Only developers can apply for project roles.'},
                status=status.HTTP_403_FORBIDDEN
            )

        # 2. Developer must have a profile
        if not Profile.objects.filter(user=request.user).exists():
            return Response(
                {'message': 'Please create your developer profile before applying.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 3. Find the requested project requirement
        requirement = get_object_or_404(
            ProjectRequirement.objects.select_related('project', 'role'),
            pk=requirement_id
        )

        project = requirement.project

        # 4. Cannot apply to your own project
        if project.owner_id == request.user.id:
            return Response(
                {'message': 'You cannot apply to your own project.'},
                status=status.HTTP_403_FORBIDDEN
            )

        # 5. Project must be recruiting
        if project.status != Project.Status.RECRUITING:
            return Response(
                {'message': 'Applications are only allowed for recruiting projects.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 6. Check whether this role is already full
        if requirement.team_members.count() >= requirement.members_needed:
            return Response(
                {'message': 'This role has already reached its required member count.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 7. Prevent duplicate applications
        existing_application = ProjectApplication.objects.filter(
            applicant=request.user,
            requirement=requirement
        ).exists()

        if existing_application:
            return Response(
                {'message': 'You have already applied for this role.'},
                status=status.HTTP_409_CONFLICT
            )

        # 8. Validate and save the application
        serializer = ProjectApplicationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            with transaction.atomic():
                application = serializer.save(
                    applicant=request.user,
                    requirement=requirement
                )
        except IntegrityError:
            # Protect against simultaneous duplicate submissions
            return Response(
                {'message': 'You have already applied for this role.'},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                'message': 'Application submitted successfully.',
                'application': DeveloperApplicationSerializer(
                    application
                ).data
            },
            status=status.HTTP_201_CREATED
        )


class MyApplicationsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role not in ['DEVELOPER', 'BOTH']:
            return Response(
                {'message': 'Only developers can view their applications.'},
                status=status.HTTP_403_FORBIDDEN
            )

        applications = ProjectApplication.objects.filter(
            applicant=request.user
        ).select_related(
            'requirement__project',
            'requirement__role'
        ).order_by('-applied_at')

        serializer = DeveloperApplicationSerializer(
            applications,
            many=True
        )

        return Response(serializer.data, status=status.HTTP_200_OK)


class WithdrawApplicationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, application_id):

        application = get_object_or_404(
            ProjectApplication,
            pk=application_id,
            applicant=request.user
        )

        if application.status != ProjectApplication.Status.PENDING:
            return Response(
                {'message': 'Only pending applications can be withdrawn.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        application.status = ProjectApplication.Status.WITHDRAWN
        application.save(update_fields=['status', 'updated_at'])

        serializer = DeveloperApplicationSerializer(application)

        return Response(
            {
                'message': 'Application withdrawn successfully.',
                'application': serializer.data
            },
            status=status.HTTP_200_OK
        )



class ProjectApplicationsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, project_id):

        # Only the project owner can view applicants
        project = get_object_or_404(
            Project,
            pk=project_id,
            owner=request.user
        )

        # Retrieve applications and related profile data
        applications = list(
            ProjectApplication.objects.filter(
                requirement__project=project
            ).select_related(
                'applicant',
                'applicant__profile',
                'requirement',
                'requirement__role'
            ).prefetch_related(
                'applicant__profile__skills',
                'applicant__profile__roles',
                'requirement__required_skills'
            ).order_by('-applied_at')
        )

        # Calculate each applicant's score for the exact role applied for
        for application in applications:
            application.match_result = calculate_match_score(
                application.applicant.profile,
                application.requirement
            )

        # Sort applicants by requirement and match score.
        # Only pending applications receive a review rank.
        applications.sort(
            key=lambda app: (
                app.requirement_id,
                app.status != ProjectApplication.Status.PENDING,
                -app.match_result['match_percentage']
                if app.status == ProjectApplication.Status.PENDING
                else 0
            )
        )

        # Assign ranks separately for each project requirement
        requirement_ranks = {}

        for application in applications:

            if application.status == ProjectApplication.Status.PENDING:

                requirement_id = application.requirement_id

                requirement_ranks[requirement_id] = (
                    requirement_ranks.get(requirement_id, 0) + 1
                )

                application.match_rank = requirement_ranks[requirement_id]

            else:
                # Accepted, rejected and withdrawn applications
                # remain visible but do not receive a pending rank.
                application.match_rank = None

        serializer = OwnerApplicationSerializer(
            applications,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class AcceptApplicationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, application_id):

        with transaction.atomic():

            # Find the application and its project
            application = get_object_or_404(
                ProjectApplication.objects.select_related(
                    'requirement__project'
                ),
                pk=application_id
            )

            project_id = application.requirement.project_id

            # Lock the project so concurrent acceptances
            # for this project are processed one at a time
            project = get_object_or_404(
                Project.objects.select_for_update(),
                pk=project_id,
                owner=request.user
            )

            # Lock and reload the application
            application = get_object_or_404(
                ProjectApplication.objects.select_for_update(),
                pk=application_id,
                requirement__project=project
            )

            requirement = get_object_or_404(
                ProjectRequirement.objects.select_for_update(),
                pk=application.requirement_id
            )

            if application.status != ProjectApplication.Status.PENDING:
                return Response(
                    {'message': 'Only pending applications can be accepted.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if project.status != Project.Status.RECRUITING:
                return Response(
                    {'message': 'This project is no longer recruiting.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Check role capacity
            current_members = TeamMember.objects.filter(
                requirement=requirement
            ).count()

            if current_members >= requirement.members_needed:
                return Response(
                    {'message': 'This role is already full.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Create the team membership
            TeamMember.objects.create(
                user=application.applicant,
                requirement=requirement
            )

            application.status = ProjectApplication.Status.ACCEPTED
            application.save(update_fields=['status', 'updated_at'])

            # Check whether every project requirement is full
            requirements = list(
                ProjectRequirement.objects.filter(
                    project=project
                )
            )

            all_roles_full = (
                bool(requirements)
                and all(
                    TeamMember.objects.filter(
                        requirement=req
                    ).count() >= req.members_needed
                    for req in requirements
                )
            )

            if all_roles_full:
                project.status = Project.Status.IN_PROGRESS
                project.save(update_fields=['status', 'updated_at'])

        return Response(
            {
                'message': 'Application accepted and developer added to the team.',
                'application_id': application.id,
                'application_status': application.status,
                'project_status': project.status
            },
            status=status.HTTP_200_OK
        )


class RejectApplicationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, application_id):

        with transaction.atomic():

            application = get_object_or_404(
                ProjectApplication.objects.select_related(
                    'requirement__project'
                ),
                pk=application_id
            )

            project_id = application.requirement.project_id

            # Only the project owner can reject applications
            project = get_object_or_404(
                Project.objects.select_for_update(),
                pk=project_id,
                owner=request.user
            )

            application = get_object_or_404(
                ProjectApplication.objects.select_for_update(),
                pk=application_id,
                requirement__project=project
            )

            if application.status != ProjectApplication.Status.PENDING:
                return Response(
                    {'message': 'Only pending applications can be rejected.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            application.status = ProjectApplication.Status.REJECTED
            application.save(update_fields=['status', 'updated_at'])

        return Response(
            {
                'message': 'Application rejected successfully.',
                'application_id': application.id,
                'application_status': application.status
            },
            status=status.HTTP_200_OK
        )

