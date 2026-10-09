
import axios from "axios";

const API_BASE_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function getIncidents() {
  const response = await api.get("/incidents");
  return response.data;
}

export async function getSignals() {
  const response = await api.get("/signals");
  return response.data;
}

export async function processSignal(signalId) {
  const response = await api.post(`/signals/${signalId}/process`);
  return response.data;
}

export default api;