const API_BASE_URL = process.env.REACT_APP_API_URL || "http://127.0.0.1:8000";

export const API_ENDPOINTS = {
  // Auth endpoints
  LOGIN: `${API_BASE_URL}/users/login/`,
  REGISTER: `${API_BASE_URL}/users/register/`,
  VALIDATE_TOKEN: `${API_BASE_URL}/users/validate_token/`,
  VERIFY_USERNAME_EMAIL: `${API_BASE_URL}/users/verify-username-email/`,
  RESET_PASSWORD: `${API_BASE_URL}/users/reset-password/`,
  
  // User endpoints
  USER_PROFILE: `${API_BASE_URL}/users/user/profile/`,
  MOOD_HISTORY: (userId) => `${API_BASE_URL}/users/mood_history/${userId}/`,
  RECOMMENDATIONS: (userId) => `${API_BASE_URL}/users/recommendations/${userId}/`,
  
  // API endpoints
  TEXT_EMOTION: `${API_BASE_URL}/api/text_emotion/`,
  FACIAL_EMOTION: `${API_BASE_URL}/api/facial_emotion/`,
  SPEECH_EMOTION: `${API_BASE_URL}/api/speech_emotion/`,
  MUSIC_RECOMMENDATION: `${API_BASE_URL}/api/music_recommendation/`,
};

export default API_BASE_URL;
