import { NavLink, Outlet, useNavigate, useParams } from "react-router-dom";
import { useEffect, useState, useCallback } from "react";
import { api } from "../api";
import { useAuth } from "../context/AuthContext";

export default function Layout() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const { conversationId } = useParams();
  const [conversations, setConversations] = useState([]);

  const loadConversations = useCallback(() => {
    api.listConversations().then(setConversations).catch(() => {});
  }, []);

  useEffect(() => {
    loadConversations();
    const interval = setInterval(loadConversations, 5000);
    return () => clearInterval(interval);
  }, [loadConversations]);

  async function handleDelete(e, id) {
    e.stopPropagation();
    await api.deleteConversation(id);
    loadConversations();
    if (String(id) === conversationId) navigate("/chat");
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="sidebar-logo">🛍 ShopMind</div>

        <NavLink to="/dashboard" className={({ isActive }) => "nav-link" + (isActive ? " active" : "")}>
          📊 Dashboard
        </NavLink>
        <NavLink to="/chat" className={({ isActive }) => "nav-link" + (isActive ? " active" : "")} end>
          💬 New Chat
        </NavLink>
        <NavLink to="/history" className={({ isActive }) => "nav-link" + (isActive ? " active" : "")}>
          🕘 Full History
        </NavLink>
        <NavLink to="/cart" className={({ isActive }) => "nav-link" + (isActive ? " active" : "")}>
          🛒 Cart
        </NavLink>
        <NavLink to="/orders" className={({ isActive }) => "nav-link" + (isActive ? " active" : "")}>
          📦 Orders
        </NavLink>

        <div style={{ marginTop: 18, fontSize: 12, color: "var(--text-dim)", padding: "0 6px" }}>
          RECENT CONVERSATIONS
        </div>
        <div className="history-list">
          {conversations.slice(0, 15).map((c) => (
            <div
              key={c.id}
              className={"history-item" + (String(c.id) === conversationId ? " active" : "")}
              onClick={() => navigate(`/chat/${c.id}`)}
            >
              <span>{c.title}</span>
              <span className="del-btn" onClick={(e) => handleDelete(e, c.id)}>✕</span>
            </div>
          ))}
          {conversations.length === 0 && (
            <div style={{ color: "var(--text-dim)", fontSize: 13, padding: "8px 12px" }}>
              No conversations yet
            </div>
          )}
        </div>

        <div className="sidebar-footer">
          <span>{user?.full_name || user?.email}</span>
          <button className="btn-ghost" style={{ padding: "4px 10px", fontSize: 12 }} onClick={() => { logout(); navigate("/login"); }}>
            Logout
          </button>
        </div>
      </aside>

      <main className="main-panel">
        <Outlet context={{ refreshConversations: loadConversations }} />
      </main>
    </div>
  );
}
