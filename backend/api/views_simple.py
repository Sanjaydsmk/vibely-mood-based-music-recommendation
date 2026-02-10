from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .simple_emotion import simple_text_emotion, simple_music_recommendation
import mimetypes
import tempfile
import os

@api_view(['POST'])
@permission_classes([AllowAny])
def text_emotion(request):
    """
    Simple text emotion detection without heavy ML models.
    """
    data = request.data
    text = data.get("text", "") if data else ""

    if not text:
        return Response({"error": "No text provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        emotion = simple_text_emotion(text)
        recommendations = simple_music_recommendation(emotion)
        return Response({"emotion": emotion, "recommendations": recommendations})
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([AllowAny])
def facial_emotion(request):
    """
    Simple facial emotion detection - returns random emotion for now.
    """
    if "file" not in request.FILES:
        return Response({"error": "No image file provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # For now, just return a random emotion
        import random
        emotions = ["sadness", "joy", "love", "anger", "fear"]
        emotion = random.choice(emotions)
        recommendations = simple_music_recommendation(emotion)
        return Response({"emotion": emotion, "recommendations": recommendations})
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([AllowAny])
def speech_emotion(request):
    """
    Simple speech emotion detection - returns random emotion for now.
    """
    if "file" not in request.FILES:
        return Response({"error": "No audio file provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # For now, just return a random emotion
        import random
        emotions = ["sadness", "joy", "love", "anger", "fear"]
        emotion = random.choice(emotions)
        recommendations = simple_music_recommendation(emotion)
        return Response({"emotion": emotion, "recommendations": recommendations})
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([AllowAny])
def music_recommendation(request):
    """
    Simple music recommendation based on emotion.
    """
    data = request.data
    emotion = data.get("emotion", "").lower() if data else ""

    if not emotion:
        return Response({"error": "No emotion provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        recommendations = simple_music_recommendation(emotion)
        return Response({"recommendations": recommendations})
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
