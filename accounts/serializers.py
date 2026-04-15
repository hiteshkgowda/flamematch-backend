from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Profile
        fields = ('id', 'username', 'user', 'name', 'age', 'birthdate', 'gender', 'bio',
                  'prompt_question', 'prompt_answer',
                  'interests', 'photo_urls', 'location',
                  'instagram_url', 'spotify_url',
                  'preferred_gender', 'min_age_pref', 'max_age_pref',
                  'is_verified', 'is_incognito', 'is_premium',
                  'super_likes_remaining', 'created_at')
        read_only_fields = ('user', 'is_verified', 'is_premium', 'created_at')


class UserProfileSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'profile')
