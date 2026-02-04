import axios from "axios";

const API_URL = "http://localhost:8000/api/v1";

const api = axios.create({
  baseURL: API_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  register: (data) => api.post("/auth/register", data),
  login: (data) => api.post("/auth/login", data),
};

export const clientsAPI = {
  getAll: () => api.get("/clients/"),
  create: (data) => api.post("/clients/", data),
  delete: (id) => api.delete(`/clients/${id}`),
};

export const statsAPI = {
  getStats: () => api.get("/stats/"),
};

export default api;
