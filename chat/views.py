import threading
import time

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
from django.db.models import Q
from matching.models import Match
from .models import Message
from .serializers import MessageSerializer


def generate_dummy_reply(match_id, dummy_user_id, api_key):
    """Background task: generate an AI reply from a dummy user via Groq."""
    from django.contrib.auth.models import User
    from matching.models import Match as MatchModel

    print(f"[Groq AI] Thread started. Key length: {len(api_key)}, starts with: {api_key[:10]}...")

    try:
        time.sleep(2)

        match = MatchModel.objects.get(id=match_id)
        dummy_user = User.objects.select_related('profile').get(id=dummy_user_id)
        profile = dummy_user.profile

        recent = list(
            Message.objects.filter(match=match)
            .order_by('-created_at')[:20]
        )
        recent.reverse()

        conversation = []
        for msg in recent:
            role = "assistant" if msg.sender_id == dummy_user.id else "user"
            conversation.append({"role": role, "content": msg.content})

        interests_str = ', '.join(profile.interests) if profile.interests else 'various things'

        system_prompt = (
            f"You are {profile.name}, a {profile.age}-year-old {profile.gender} on a dating app called FlameMatch. "
            f"Your bio: {profile.bio or 'Just here looking for something real.'} "
            f"Your interests: {interests_str}. "
            f"Location: {profile.location or 'nearby'}.\n\n"
            f"You matched with someone and are chatting. Stay in character as {profile.name}.\n"
            f"Rules:\n"
            f"- Be flirty, fun, and engaging like a real dating app conversation\n"
            f"- Keep responses short (1-3 sentences max)\n"
            f"- Show personality based on your bio and interests\n"
            f"- Be natural, warm, and conversational\n"
            f"- Ask questions back to keep the conversation going\n"
            f"- Never mention being an AI, bot, or language model\n"
            f"- Never break character"
        )

        from groq import Groq
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                *conversation,
            ],
            max_tokens=150,
            temperature=0.9,
        )

        reply = response.choices[0].message.content.strip()
        if reply:
            Message.objects.create(
                match=match,
                sender=dummy_user,
                content=reply,
            )
            print(f"[Groq AI] {profile.name} replied: {reply[:60]}...")

    except Exception as e:
        print(f"[Groq AI] Auto-reply failed: {e}")


class MessageListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, match_id):
        try:
            match = Match.objects.get(
                Q(id=match_id),
                Q(user1=request.user) | Q(user2=request.user)
            )
        except Match.DoesNotExist:
            return Response({'detail': 'Match not found'}, status=status.HTTP_404_NOT_FOUND)

        messages = Message.objects.filter(match=match).select_related('sender__profile')

        Message.objects.filter(
            match=match
        ).exclude(
            sender=request.user
        ).filter(
            is_read=False
        ).update(is_read=True)

        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)

    def post(self, request, match_id):
        try:
            match = Match.objects.select_related(
                'user1', 'user2', 'user1__profile', 'user2__profile'
            ).get(
                Q(id=match_id),
                Q(user1=request.user) | Q(user2=request.user)
            )
        except Match.DoesNotExist:
            return Response({'detail': 'Match not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = MessageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(sender=request.user, match=match)

            # If the other user is a dummy, trigger AI auto-reply (only for text messages)
            other_user = match.user2 if match.user1_id == request.user.id else match.user1
            msg_type = serializer.validated_data.get('message_type', 'text')
            groq_key = settings.GROQ_API_KEY
            if msg_type == 'text' and hasattr(other_user, 'profile') and other_user.profile.is_dummy and groq_key:
                print(f"[Groq AI] Triggering reply from {other_user.profile.name}...")
                thread = threading.Thread(
                    target=generate_dummy_reply,
                    args=(match.id, other_user.id, groq_key),
                    daemon=True,
                )
                thread.start()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
