from rest_framework import serializers
from .models import Swipe, Match, DateRequest
from accounts.serializers import ProfileSerializer


class SwipeSerializer(serializers.Serializer):
    swiped_id = serializers.IntegerField()
    direction = serializers.ChoiceField(choices=['like', 'dislike'])


class MatchSerializer(serializers.ModelSerializer):
    other_user = serializers.SerializerMethodField()

    class Meta:
        model = Match
        fields = ('id', 'user1', 'user2', 'other_user', 'created_at')

    def get_other_user(self, obj):
        request = self.context.get('request')
        if not request:
            return None
        # Compare by ID to avoid object comparison issues
        if obj.user1_id == request.user.id:
            other = obj.user2
        else:
            other = obj.user1
        try:
            profile = other.profile
            return ProfileSerializer(profile).data
        except Exception:
            return None


class DateRequestSerializer(serializers.ModelSerializer):
    requester_name = serializers.SerializerMethodField()

    class Meta:
        model = DateRequest
        fields = ('id', 'match', 'requester', 'requester_name', 'proposed_datetime', 'location', 'status', 'created_at')
        read_only_fields = ('requester', 'match', 'created_at', 'status')

    def get_requester_name(self, obj):
        try:
            return obj.requester.profile.name
        except Exception:
            return obj.requester.username
