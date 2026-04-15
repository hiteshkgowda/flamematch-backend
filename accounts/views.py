import os
import uuid
from io import BytesIO
from PIL import Image, ImageEnhance
from django.conf import settings
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from django.contrib.auth.models import User
from .models import Profile
from .serializers import RegisterSerializer, ProfileSerializer, UserProfileSerializer


# ── HD image processing ──────────────────────────────────────────────
HD_MAX_SIZE   = (1080, 1080)   # max dimension (portrait-friendly)
HD_QUALITY    = 95             # JPEG quality (1-95, 95 = near-lossless)
HD_SHARPNESS  = 1.15           # slight sharpness boost
HD_CONTRAST   = 1.05           # very slight contrast lift


def process_to_hd(file_obj):
    """
    Open any uploaded image, upscale/downscale to HD resolution,
    apply light sharpness + contrast enhancement, and return
    a BytesIO of the final high-quality JPEG.
    """
    img = Image.open(file_obj)

    # Convert palette / RGBA / P modes to RGB so JPEG save works
    if img.mode in ('RGBA', 'P', 'LA'):
        background = Image.new('RGB', img.size, (255, 255, 255))
        if img.mode == 'P':
            img = img.convert('RGBA')
        background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
        img = background
    elif img.mode != 'RGB':
        img = img.convert('RGB')

    # Use LANCZOS for high-quality resampling
    img.thumbnail(HD_MAX_SIZE, Image.LANCZOS)

    # Light enhancement passes
    img = ImageEnhance.Sharpness(img).enhance(HD_SHARPNESS)
    img = ImageEnhance.Contrast(img).enhance(HD_CONTRAST)

    output = BytesIO()
    img.save(output, format='JPEG', quality=HD_QUALITY, optimize=True)
    output.seek(0)
    return output
# ─────────────────────────────────────────────────────────────────────


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            profile = request.user.profile
            serializer = ProfileSerializer(profile)
            return Response(serializer.data)
        except Profile.DoesNotExist:
            return Response({'detail': 'Profile not found'}, status=status.HTTP_404_NOT_FOUND)

    def post(self, request):
        if hasattr(request.user, 'profile'):
            return Response({'detail': 'Profile already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = ProfileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request):
        try:
            profile = request.user.profile
        except Profile.DoesNotExist:
            return Response({'detail': 'Profile not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        try:
            profile = Profile.objects.get(user_id=user_id)
            serializer = ProfileSerializer(profile)
            return Response(serializer.data)
        except Profile.DoesNotExist:
            return Response({'detail': 'Profile not found'}, status=status.HTTP_404_NOT_FOUND)


class PhotoUploadView(APIView):
    """Upload profile photos as files — saved as HD-quality JPEG."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        files = request.FILES.getlist('photos')
        if not files:
            return Response({'detail': 'No files provided'}, status=status.HTTP_400_BAD_REQUEST)

        upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploads', str(request.user.id))
        os.makedirs(upload_dir, exist_ok=True)

        urls = []
        for f in files:
            try:
                hd_data = process_to_hd(f)
                filename = f"{uuid.uuid4().hex[:12]}.jpg"   # always .jpg after HD processing
                filepath = os.path.join(upload_dir, filename)
                with open(filepath, 'wb') as dest:
                    dest.write(hd_data.read())
            except Exception:
                # Fallback: save original file as-is if processing fails
                ext = os.path.splitext(f.name)[1] or '.jpg'
                filename = f"{uuid.uuid4().hex[:12]}{ext}"
                filepath = os.path.join(upload_dir, filename)
                f.seek(0)
                with open(filepath, 'wb+') as dest:
                    for chunk in f.chunks():
                        dest.write(chunk)

            urls.append(f"/media/uploads/{request.user.id}/{filename}")

        return Response({'urls': urls}, status=status.HTTP_201_CREATED)
