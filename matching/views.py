from datetime import date

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Swipe, Match, Report, DateRequest
from .serializers import SwipeSerializer, MatchSerializer, DateRequestSerializer
from accounts.serializers import ProfileSerializer
from accounts.models import Profile


class DiscoverView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        swiped_user_ids = Swipe.objects.filter(
            swiper=request.user
        ).values_list('swiped_id', flat=True)

        profiles = Profile.objects.exclude(
            user=request.user
        ).exclude(
            user_id__in=swiped_user_ids
        ).select_related('user')

        # Gender filtering: males see females, females see males
        try:
            user_gender = request.user.profile.gender
            if user_gender == 'male':
                profiles = profiles.filter(gender='female')
            elif user_gender == 'female':
                profiles = profiles.filter(gender='male')
        except Profile.DoesNotExist:
            pass

        profiles = profiles.order_by('?')[:50]
        serializer = ProfileSerializer(profiles, many=True)
        return Response(serializer.data)


class AllProfilesView(APIView):
    """Return all profiles (for browse/list view)."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profiles = Profile.objects.exclude(
            user=request.user
        ).select_related('user')

        # Gender filtering: males see females, females see males
        try:
            user_gender = request.user.profile.gender
            if user_gender == 'male':
                profiles = profiles.filter(gender='female')
            elif user_gender == 'female':
                profiles = profiles.filter(gender='male')
        except Profile.DoesNotExist:
            pass

        profiles = profiles.order_by('-created_at')
        serializer = ProfileSerializer(profiles, many=True)
        return Response(serializer.data)


class SwipeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SwipeSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        swiped_id = serializer.validated_data['swiped_id']
        direction = serializer.validated_data['direction']

        if swiped_id == request.user.id:
            return Response({'detail': 'Cannot swipe yourself'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            swiped_user = User.objects.get(id=swiped_id)
        except User.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

        # Handle super like limit
        if direction == 'superlike':
            try:
                profile = request.user.profile
                today = date.today()
                if profile.super_likes_reset_date != today:
                    profile.super_likes_remaining = 3
                    profile.super_likes_reset_date = today
                    profile.save()
                if profile.super_likes_remaining <= 0:
                    return Response({'detail': 'No super likes remaining today'}, status=status.HTTP_400_BAD_REQUEST)
                profile.super_likes_remaining -= 1
                profile.save()
            except Exception:
                pass

        # Treat superlike as like for matching purposes
        swipe_direction = 'like' if direction == 'superlike' else direction

        swipe, created = Swipe.objects.get_or_create(
            swiper=request.user,
            swiped=swiped_user,
            defaults={'direction': swipe_direction}
        )

        if not created:
            return Response({'detail': 'Already swiped'}, status=status.HTTP_400_BAD_REQUEST)

        is_match = False
        match_data = None

        if swipe_direction == 'like':
            # If the swiped user is a dummy, auto-create their like back
            try:
                swiped_profile = swiped_user.profile
                if swiped_profile.is_dummy:
                    Swipe.objects.get_or_create(
                        swiper=swiped_user,
                        swiped=request.user,
                        defaults={'direction': 'like'}
                    )
            except Exception:
                pass

            # Check for mutual like
            mutual = Swipe.objects.filter(
                swiper=swiped_user,
                swiped=request.user,
                direction='like'
            ).exists()

            if mutual:
                user1 = min(request.user, swiped_user, key=lambda u: u.id)
                user2 = max(request.user, swiped_user, key=lambda u: u.id)
                match, _ = Match.objects.get_or_create(user1=user1, user2=user2)
                match = Match.objects.select_related(
                    'user1', 'user2', 'user1__profile', 'user2__profile'
                ).get(id=match.id)
                is_match = True
                match_data = MatchSerializer(match, context={'request': request}).data

        return Response({
            'direction': direction,
            'is_match': is_match,
            'match': match_data,
            'super_likes_remaining': getattr(request.user, 'profile', None) and request.user.profile.super_likes_remaining,
        })


class UndoSwipeView(APIView):
    """Undo the last swipe."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        last_swipe = Swipe.objects.filter(
            swiper=request.user
        ).order_by('-created_at').first()

        if not last_swipe:
            return Response({'detail': 'No swipe to undo'}, status=status.HTTP_404_NOT_FOUND)

        swiped_user = last_swipe.swiped

        # Delete any match that was created
        Match.objects.filter(
            Q(user1=request.user, user2=swiped_user) |
            Q(user1=swiped_user, user2=request.user)
        ).delete()

        # Delete the dummy's auto-like-back if applicable
        try:
            if swiped_user.profile.is_dummy:
                Swipe.objects.filter(swiper=swiped_user, swiped=request.user).delete()
        except Exception:
            pass

        # Return the undone profile for re-display
        profile_data = None
        try:
            profile_data = ProfileSerializer(swiped_user.profile).data
        except Exception:
            pass

        last_swipe.delete()

        return Response({
            'undone': True,
            'profile': profile_data,
        })


class MatchListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        matches = Match.objects.filter(
            Q(user1=request.user) | Q(user2=request.user)
        ).select_related(
            'user1', 'user2', 'user1__profile', 'user2__profile'
        ).order_by('-created_at')

        serializer = MatchSerializer(matches, many=True, context={'request': request})
        return Response(serializer.data)


class LikedUsersView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        liked_ids = Swipe.objects.filter(
            swiper=request.user,
            direction='like'
        ).values_list('swiped_id', flat=True)

        matched_ids = set()
        matches = Match.objects.filter(
            Q(user1=request.user) | Q(user2=request.user)
        )
        for m in matches:
            matched_ids.add(m.user1_id if m.user2_id == request.user.id else m.user2_id)

        profiles = Profile.objects.filter(
            user_id__in=liked_ids
        ).select_related('user').order_by('-created_at')

        serializer = ProfileSerializer(profiles, many=True)
        results = []
        for item in serializer.data:
            item['is_matched'] = item['user'] in matched_ids
            results.append(item)
        return Response(results)


class SwipeStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        likes_given = Swipe.objects.filter(swiper=request.user, direction='like').count()
        likes_received = Swipe.objects.filter(swiped=request.user, direction='like').count()
        matches_count = Match.objects.filter(
            Q(user1=request.user) | Q(user2=request.user)
        ).count()
        total_swipes = Swipe.objects.filter(swiper=request.user).count()

        return Response({
            'likes_given': likes_given,
            'likes_received': likes_received,
            'matches': matches_count,
            'total_swipes': total_swipes,
        })


class ReportUserView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        reported_user_id = request.data.get('reported_user_id')
        reason = request.data.get('reason', 'other')
        description = request.data.get('description', '')

        if not reported_user_id:
            return Response({'detail': 'reported_user_id required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            reported_user = User.objects.get(id=reported_user_id)
        except User.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

        report, created = Report.objects.get_or_create(
            reporter=request.user,
            reported_user=reported_user,
            defaults={'reason': reason, 'description': description}
        )

        if not created:
            return Response({'detail': 'Already reported this user'}, status=status.HTTP_400_BAD_REQUEST)

        return Response({'detail': 'Report submitted', 'id': report.id}, status=status.HTTP_201_CREATED)


class ToggleIncognitoView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            profile = request.user.profile
            profile.is_incognito = not profile.is_incognito
            profile.save()
            return Response({'is_incognito': profile.is_incognito})
        except Exception:
            return Response({'detail': 'Profile not found'}, status=status.HTTP_404_NOT_FOUND)


class DateRequestListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, match_id):
        try:
            match = Match.objects.get(
                Q(id=match_id),
                Q(user1=request.user) | Q(user2=request.user)
            )
        except Match.DoesNotExist:
            return Response({'detail': 'Match not found'}, status=status.HTTP_404_NOT_FOUND)

        date_requests = DateRequest.objects.filter(match=match)
        serializer = DateRequestSerializer(date_requests, many=True)
        return Response(serializer.data)

    def post(self, request, match_id):
        try:
            match = Match.objects.get(
                Q(id=match_id),
                Q(user1=request.user) | Q(user2=request.user)
            )
        except Match.DoesNotExist:
            return Response({'detail': 'Match not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = DateRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(requester=request.user, match=match)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DateRequestUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, date_id):
        try:
            date_req = DateRequest.objects.select_related('match').get(id=date_id)
        except DateRequest.DoesNotExist:
            return Response({'detail': 'Date request not found'}, status=status.HTTP_404_NOT_FOUND)

        match = date_req.match
        if request.user.id not in (match.user1_id, match.user2_id):
            return Response({'detail': 'Not authorized'}, status=status.HTTP_403_FORBIDDEN)

        new_status = request.data.get('status')
        if new_status not in ('accepted', 'declined'):
            return Response({'detail': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)

        date_req.status = new_status
        date_req.save()
        serializer = DateRequestSerializer(date_req)
        return Response(serializer.data)
