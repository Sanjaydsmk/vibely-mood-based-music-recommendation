import axios from "axios";
import { API_ENDPOINTS } from "../config/api";

export const register = async (username, password, email) => {
  try {
    await axios.post(API_ENDPOINTS.REGISTER, {
      username,
      password,
      email,
    });
  } catch (error) {
    console.error("Registration error:", error);
  }
};
