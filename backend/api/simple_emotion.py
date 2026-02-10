import re
from typing import Dict, List

def simple_text_emotion(text: str) -> str:
    """
    Simple rule-based emotion detection for text.
    This is a fallback when ML models are not available.
    """
    text = text.lower().strip()
    
    # Define emotion keywords with more comprehensive coverage
    emotions = {
        "sadness": ["sad", "unhappy", "depressed", "lonely", "cry", "crying", "tears", "grief", "sorrow", "miserable", "down", "blue", "hurt", "pain", "heartbroken", "disappointed", "melancholy"],
        "joy": ["happy", "happiness", "joy", "excited", "glad", "delighted", "cheerful", "pleased", "ecstatic", "thrilled", "wonderful", "great", "amazing", "fantastic", "awesome", "good", "fantastic", "love", "content", "satisfied"],
        "love": ["love", "adore", "cherish", "affection", "romantic", "heart", "care", "beloved", "dear", "sweetheart", "passion", "loving", "fond"],
        "anger": ["angry", "mad", "furious", "rage", "irritated", "annoyed", "frustrated", "upset", "livid", "outraged", "resentful", "hostile", "angry", "disgusted"],
        "fear": ["scared", "afraid", "fear", "terrified", "anxious", "worried", "nervous", "panic", "dread", "frightened", "horrified", "fearful", "insecure", "uneasy"]
    }
    
    # Count emotion keywords in text
    emotion_scores = {}
    for emotion, keywords in emotions.items():
        score = 0
        for keyword in keywords:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(keyword) + r'\b'
            matches = re.findall(pattern, text)
            score += len(matches)
        emotion_scores[emotion] = score
    
    # Return emotion with highest score, or default to "joy"
    if max(emotion_scores.values()) == 0:
        return "joy"  # Default emotion
    
    return max(emotion_scores, key=emotion_scores.get)

def simple_music_recommendation(emotion: str) -> List[Dict]:
    """
    Simple music recommendations based on emotion.
    This is a fallback when Spotify API is not available.
    """
    recommendations = {
        "sadness": [
            {"name": "Ninna Hesaru", "artist": "V. Harikrishna", "preview_url": "https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/ninna-hesaru-kannada/300/300.jpg"},
            {"name": "Cheluve Ninna", "artist": "Sonu Nigam", "preview_url": "https://open.spotify.com/track/5iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/5iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/cheluve-ninna-kannada/300/300.jpg"},
            {"name": "Mounaguru", "artist": "Mano", "preview_url": "https://open.spotify.com/track/6iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/6iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/mounaguru-telugu/300/300.jpg"},
            {"name": "Oohalu Gusagusalaade", "artist": "Kailash Kher", "preview_url": "https://open.spotify.com/track/7iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/7iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/oohalu-telugu/300/300.jpg"},
            {"name": "Vennello Aadapadithe", "artist": "Karthik", "preview_url": "https://open.spotify.com/track/8iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/8iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/vennelo-telugu/300/300.jpg"}
        ],
        "joy": [
            {"name": "Kolaveri Di", "artist": "Dhanush", "preview_url": "https://open.spotify.com/track/1iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/1iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/kolaveri-di-tamil/300/300.jpg"},
            {"name": "Ringa Ringa", "artist": "Devi Sri Prasad", "preview_url": "https://open.spotify.com/track/2iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/2iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/ringa-ringa-telugu/300/300.jpg"},
            {"name": "Why This Kolaveri Di", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/3iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/3iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/why-kolaveri-tamil/300/300.jpg"},
            {"name": "Udayam", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/udayam-tamil/300/300.jpg"},
            {"name": "Chennai Express", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/5iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/5iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/chennai-express-tamil/300/300.jpg"}
        ],
        "love": [
            {"name": "Mellaga", "artist": "Tippu", "preview_url": "https://open.spotify.com/track/6iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/6iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/mellaga-telugu/300/300.jpg"},
            {"name": "Neeve", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/7iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/7iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/neeve-tamil/300/300.jpg"},
            {"name": "Kadhale Kadal", "artist": "A.R. Rahman", "preview_url": "https://open.spotify.com/track/8iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/8iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/kadhale-kadal-tamil/300/300.jpg"},
            {"name": "Enna Satham", "artist": "Yuvan Shankar Raja", "preview_url": "https://open.spotify.com/track/9iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/9iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/enna-satham-tamil/300/300.jpg"},
            {"name": "Munni", "artist": "Mika Singh", "preview_url": "https://open.spotify.com/track/0iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/0iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/munni-hindi/300/300.jpg"}
        ],
        "anger": [
            {"name": "Arjun Reddy", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/1iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/1iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/arjun-reddy-tamil/300/300.jpg"},
            {"name": "Dhoom Machale", "artist": "Aditi Singh Sharma", "preview_url": "https://open.spotify.com/track/2iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/2iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/dhoom-machale-hindi/300/300.jpg"},
            {"name": "Simtangaaran", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/3iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/3iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/simtangaaran-tamil/300/300.jpg"},
            {"name": "Badhri", "artist": "Anirudh Ravichander", "preview_url": "https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/badhri-tamil/300/300.jpg"},
            {"name": "Tamasha", "artist": "A.R. Rahman", "preview_url": "https://open.spotify.com/track/5iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/5iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/tamasha-hindi/300/300.jpg"}
        ],
        "fear": [
            {"name": "Eega", "artist": "M.M. Keeravani", "preview_url": "https://open.spotify.com/track/6iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/6iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/eega-telugu/300/300.jpg"},
            {"name": "Anando Brahma", "artist": "V. Harikrishna", "preview_url": "https://open.spotify.com/track/7iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/7iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/anando-brahma-kannada/300/300.jpg"},
            {"name": "Ugram", "artist": "S. Thaman", "preview_url": "https://open.spotify.com/track/8iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/8iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/ugram-telugu/300/300.jpg"},
            {"name": "Billa", "artist": "Yuvan Shankar Raja", "preview_url": "https://open.spotify.com/track/9iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/9iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/billa-tamil/300/300.jpg"},
            {"name": "KGF", "artist": "Ravi Basrur", "preview_url": "https://open.spotify.com/track/0iV5W9uYEdYUVa79Axb7Rh", "external_url": "https://open.spotify.com/track/0iV5W9uYEdYUVa79Axb7Rh", "image_url": "https://picsum.photos/seed/kgf-kannada/300/300.jpg"}
        ]
    }
    
    return recommendations.get(emotion, recommendations["joy"])
