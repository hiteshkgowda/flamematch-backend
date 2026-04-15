from rest_framework import serializers
from .models import Message


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.SerializerMethodField()

    class Meta:
        model = Message
        fields = ('id', 'match', 'sender', 'sender_name', 'content', 'message_type', 'image_url', 'latitude', 'longitude', 'is_read', 'created_at')
        read_only_fields = ('sender', 'match', 'is_read', 'created_at')

    def get_sender_name(self, obj):
        if hasattr(obj.sender, 'profile'):
            return obj.sender.profile.name
        return obj.sender.username
