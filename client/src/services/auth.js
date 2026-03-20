import { computed, ref } from "vue";

const API_BASE_URL = "http://127.0.0.1:8000";

const accessToken = ref(localStorage.getItem("access_token") ?? "");
const refreshToken = ref(localStorage.getItem("refresh_token") ?? "");
const currentUser = ref(null);
const loading = ref(false);
const error = ref("");
const message = ref("");

const isLoggedIn = computed(() => Boolean(accessToken.value));

function setMessage(value) {
  message.value = value;
}

function setError(value) {
  error.value = value;
}

function clearFeedback() {
  message.value = "";
  error.value = "";
}

function persistTokens(nextAccessToken, nextRefreshToken) {
  accessToken.value = nextAccessToken ?? "";
  refreshToken.value = nextRefreshToken ?? "";
  localStorage.setItem("access_token", accessToken.value);
  localStorage.setItem("refresh_token", refreshToken.value);
}

function clearSession() {
  accessToken.value = "";
  refreshToken.value = "";
  currentUser.value = null;
  localStorage.removeItem("access_token");
  localStorage.removeItem("refresh_token");
}

async function apiRequest(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, options);
  if (!response.ok) {
    const payload = await response.json().catch(() => ({}));
    throw new Error(payload.detail ?? `Request failed (${response.status})`);
  }
  return response;
}

async function registerUser(payload) {
  loading.value = true;
  clearFeedback();
  try {
    await apiRequest("/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    setMessage("Registration successful. You can now sign in.");
    return true;
  } catch (err) {
    setError(err.message);
    return false;
  } finally {
    loading.value = false;
  }
}

async function loginUser({ username, password }) {
  loading.value = true;
  clearFeedback();
  try {
    const form = new URLSearchParams();
    form.append("username", username);
    form.append("password", password);
    const response = await apiRequest("/token", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: form.toString(),
    });
    const payload = await response.json();
    persistTokens(payload.access_token, payload.refresh_token);
    setMessage("Login successful.");
    return true;
  } catch (err) {
    setError(err.message);
    return false;
  } finally {
    loading.value = false;
  }
}

async function fetchProfile() {
  if (!accessToken.value) return false;
  loading.value = true;
  try {
    const response = await apiRequest("/users/me", {
      headers: { Authorization: `Bearer ${accessToken.value}` },
    });
    currentUser.value = await response.json();
    return true;
  } catch (err) {
    setError(err.message);
    return false;
  } finally {
    loading.value = false;
  }
}

async function refreshSession() {
  if (!refreshToken.value) return false;
  loading.value = true;
  clearFeedback();
  try {
    const response = await apiRequest("/refresh", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ refresh_token: refreshToken.value }),
    });
    const payload = await response.json();
    persistTokens(payload.access_token, payload.refresh_token);
    setMessage("Session refreshed.");
    return true;
  } catch (err) {
    setError(err.message);
    clearSession();
    return false;
  } finally {
    loading.value = false;
  }
}

async function logoutUser() {
  loading.value = true;
  clearFeedback();
  try {
    if (accessToken.value) {
      await apiRequest("/logout", {
        method: "POST",
        headers: { Authorization: `Bearer ${accessToken.value}` },
      });
    }
    clearSession();
    setMessage("Logged out.");
  } catch (err) {
    setError(err.message);
  } finally {
    loading.value = false;
  }
}

export function useAuth() {
  return {
    API_BASE_URL,
    accessToken,
    refreshToken,
    currentUser,
    loading,
    error,
    message,
    isLoggedIn,
    setMessage,
    setError,
    clearFeedback,
    registerUser,
    loginUser,
    fetchProfile,
    refreshSession,
    logoutUser,
  };
}
