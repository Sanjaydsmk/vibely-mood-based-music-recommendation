from rest_framework.decorators import api_view
from rest_framework.response import Response
from .simple_emotion import simple_text_emotion, simple_music_recommendation

@api_view(['POST'])
def test_text_emotion(request):
    try:
        text = request.data.get("text", "")
        if not text:
            return Response({"error": "No text provided"}, status=400)
        
        emotion = simple_text_emotion(text)
        recommendations = simple_music_recommendation(emotion)
        
        return Response({
            "emotion": emotion,
            "recommendations": recommendations,
            "debug": f"Processed text: {text}"
        })
    except Exception as e:
        return Response({"error": str(e)}, status=500)
