import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../api";

export default function History() {
  const [conversations, setConversations] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    api.listConversations().then(setConversations).catch(() => {});
  }, []);

  async function handleDelete(id) {
    await api.deleteConversation(id);
    setConversations((prev) => prev.filter((c) => c.id !== id));
  }

  return (
    <div>
      <div className="page-title">Conversation History</div>
      <div className="page-sub">All your past interactions with the shopping assistant.</div>

      {conversations.length === 0 && (
        <div className="card" style={{ color: "var(--text-dim)" }}>No conversations yet. Start a new chat!</div>
      )}

      {conversations.map((c) => (
        <div key={c.id} className="cart-item">
          <div style={{ cursor: "pointer" }} onClick={() => navigate(`/chat/${c.id}`)}>
            <div style={{ fontWeight: 600 }}>{c.title}</div>
            <div style={{ fontSize: 12, color: "var(--text-dim)", marginTop: 4 }}>
              {new Date(c.created_at).toLocaleString()}
            </div>
          </div>
          <button className="btn-ghost" onClick={() => handleDelete(c.id)}>Delete</button>
        </div>
      ))}
    </div>
  );
}
