
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Project
from profiles.models import OwnerProfile
from .serializers import (
    ProjectCreateSerializer,
    ProjectDetailSerializer,
    ProjectUpdateSerializer,
)


class ProjectListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    # List projects
    def get(self, request):
        projects = Project.objects.select_related(
            'owner'
        ).prefetch_related(
            'requirements__role',
            'requirements__required_skills'
        ).exclude(
            status__in=['DRAFT', 'CANCELLED']
        ).order_by('-created_at')

        serializer = ProjectDetailSerializer(
            projects,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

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

    def get_object(self):
        from django.db.models import Q
        from django.shortcuts import get_object_or_404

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
                'requirements__required_skills'
            ),
            pk=self.kwargs['pk']
        )

    # View project details
    def get(self, request, pk):
        project = self.get_object(pk)
        serializer = ProjectDetailSerializer(project)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # Update project information
    def patch(self, request, pk):
        project = self.get_object(pk)

        if project.owner != request.user:
            return Response(
                {'message': 'You cannot update another user\'s project.'},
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
        project = self.get_object(pk)

        if project.owner != request.user:
            return Response(
                {'message': 'You cannot delete another user\'s project.'},
                status=status.HTTP_403_FORBIDDEN
            )

        project.delete()

        return Response(
            {'message': 'Project deleted successfully.'},
            status=status.HTTP_200_OK
        )
