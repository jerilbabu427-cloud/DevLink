
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import DeveloperRole, Profile, Skill, OwnerProfile
from .serializers import (ProfileSerializer, SkillSerializer, DeveloperRoleSerializer, 
                          DeveloperDirectorySerializer, OwnerProfileSerializer)


class MyProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        try:
            profile = Profile.objects.get(user=request.user)

        except Profile.DoesNotExist:
            return Response(
                {'message': 'Profile not found. Please create your profile.'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProfileSerializer(profile)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):

        if Profile.objects.filter(user=request.user).exists():
            return Response(
                {'message': 'Profile already exists.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = ProfileSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request):

        try:
            profile = Profile.objects.get(user=request.user)

        except Profile.DoesNotExist:
            return Response(
                {'message': 'Profile not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProfileSerializer(
            profile,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class SkillsListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        skills = Skill.objects.all().order_by('name')

        serializer = SkillSerializer(skills, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class DeveloperDirectoryAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        developers = Profile.objects.select_related(
            'user'
        ).prefetch_related(
            'skills',
            'roles'
        ).filter(
            user__is_active=True
        )

        # Filter by developer role
        role = request.query_params.get('role')
        if role:
            developers = developers.filter(
                roles__name__icontains=role
            )

        # Filter by technical skill
        skill = request.query_params.get('skill')
        if skill:
            developers = developers.filter(
                skills__name__icontains=skill
            )

        # Filter by location
        location = request.query_params.get('location')
        if location:
            developers = developers.filter(
                location__icontains=location
            )

        # Filter by availability
        availability = request.query_params.get('availability')
        if availability:
            developers = developers.filter(
                availability=availability.upper()
            )

        developers = developers.distinct().order_by('-updated_at')

        serializer = DeveloperDirectorySerializer(
            developers,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class OwnerProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def check_owner_permission(self, request):
        return request.user.role in ['PROJECT_OWNER', 'BOTH']

    # Retrieve existing owner profile
    def get(self, request):

        if not self.check_owner_permission(request):
            return Response(
                {'message': 'Only project owners can access this profile.'},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            profile = OwnerProfile.objects.get(user=request.user)
        except OwnerProfile.DoesNotExist:
            return Response(
                {'message': 'Owner profile not found. Please create one.'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OwnerProfileSerializer(profile)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # Create owner profile
    def post(self, request):

        if not self.check_owner_permission(request):
            return Response(
                {'message': 'Only project owners can create an owner profile.'},
                status=status.HTTP_403_FORBIDDEN
            )

        if OwnerProfile.objects.filter(user=request.user).exists():
            return Response(
                {'message': 'Owner profile already exists.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = OwnerProfileSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # Update owner profile
    def patch(self, request):

        if not self.check_owner_permission(request):
            return Response(
                {'message': 'Only project owners can update an owner profile.'},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            profile = OwnerProfile.objects.get(user=request.user)
        except OwnerProfile.DoesNotExist:
            return Response(
                {'message': 'Owner profile not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OwnerProfileSerializer(
            profile,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class RolesListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        roles = DeveloperRole.objects.all().order_by('name')
        serializer = DeveloperRoleSerializer(roles, many=True)
        return Response(serializer.data)
