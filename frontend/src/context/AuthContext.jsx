import { createContext, useContext, useState } from "react";
import { api, saveSession, clearSession, getSessionUser } from "../api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(getSessionUser());

  async function login(email, password) {
    const data = await api.login(email, password);
    saveSession(data.access_token, data.user);
    setUser(data.user);
    return data.user;
  }

  async function register(email, password, full_name) {
    const data = await api.register(email, password, full_name);
    saveSession(data.access_token, data.user);
    setUser(data.user);
    return data.user;
  }

  function logout() {
    clearSession();
    setUser(null);
  }

  return (
    <AuthContext.Provider value={{ user, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
