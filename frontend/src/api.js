const BASE_URL = "http://localhost:8000";

function getToken() {
  return localStorage.getItem("token");
}

async function request(path, { method = "GET", body, auth = true, form = false } = {}) {
  const headers = {};
  if (!form) headers["Content-Type"] = "application/json";
  if (auth) {
    const token = getToken();
    if (token) headers["Authorization"] = `Bearer ${token}`;
  }

  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers,
    body: form ? body : body ? JSON.stringify(body) : undefined,
  });

  if (!res.ok) {
    let detail = "Request failed";
    try {
      const data = await res.json();
      detail = data.detail || detail;
    } catch (_) {}
    const err = new Error(detail);
    err.status = res.status;
    throw err;
  }

  if (res.status === 204) return null;
  return res.json();
}

export const api = {
  register: (email, password, full_name) =>
    request("/api/auth/register", { method: "POST", body: { email, password, full_name }, auth: false }),

  login: (email, password) => {
    const form = new URLSearchParams();
    form.append("username", email);
    form.append("password", password);
    return request("/api/auth/login", { method: "POST", body: form, auth: false, form: true });
  },

  me: () => request("/api/auth/me"),

  chat: (message, conversation_id) =>
    request("/api/chat", { method: "POST", body: { message, conversation_id } }),

  listConversations: () => request("/api/chat/conversations"),
  getConversation: (id) => request(`/api/chat/conversations/${id}`),
  deleteConversation: (id) => request(`/api/chat/conversations/${id}`, { method: "DELETE" }),

  listProducts: () => request("/api/products", { auth: false }),

  getCart: () => request("/api/cart"),
  addToCart: (product_id, quantity = 1) =>
    request("/api/cart", { method: "POST", body: { product_id, quantity } }),
  removeFromCart: (id) => request(`/api/cart/${id}`, { method: "DELETE" }),

  listOrders: () => request("/api/orders"),
};

export function saveSession(token, user) {
  localStorage.setItem("token", token);
  localStorage.setItem("user", JSON.stringify(user));
}

export function clearSession() {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
}

export function getSessionUser() {
  const raw = localStorage.getItem("user");
  return raw ? JSON.parse(raw) : null;
}
