import { useEffect, useRef, useState } from "react";
import { useNavigate, useParams, useOutletContext } from "react-router-dom";
import ReactMarkdown from "react-markdown";
import { api } from "../api";

const SUGGESTIONS = [
  "Recommend a laptop under 1000",
  "Show me headphones",
  "Compare smartwatches",
  "What's my order status?",
];

export default function Chat() {
  const { conversationId } = useParams();
  const navigate = useNavigate();
  const outletCtx = useOutletContext();
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [openTrace, setOpenTrace] = useState({});
  const scrollRef = useRef(null);

  useEffect(() => {
    if (conversationId) {
      api.getConversation(conversationId).then((conv) => {
        setMessages(conv.messages || []);
      }).catch(() => setMessages([]));
    } else {
      setMessages([]);
    }
  }, [conversationId]);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function sendMessage(text) {
    const content = (text ?? input).trim();
    if (!content || loading) return;
    setInput("");
    setLoading(true);

    setMessages((prev) => [...prev, { id: `tmp-${Date.now()}`, role: "user", content }]);

    try {
      const res = await api.chat(content, conversationId ? Number(conversationId) : undefined);
      setMessages((prev) => [
        ...prev,
        { id: `tmp-r-${Date.now()}`, role: "assistant", content: res.reply, agent_trace: JSON.stringify(res.trace.steps) },
      ]);
      outletCtx?.refreshConversations?.();
      if (!conversationId) {
        navigate(`/chat/${res.conversation_id}`, { replace: true });
      }
    } catch (err) {
      setMessages((prev) => [...prev, { id: `err-${Date.now()}`, role: "assistant", content: `⚠️ ${err.message}` }]);
    } finally {
      setLoading(false);
    }
  }

  function toggleTrace(id) {
    setOpenTrace((prev) => ({ ...prev, [id]: !prev[id] }));
  }

  return (
    <div className="chat-page">
      {messages.length === 0 ? (
        <div className="empty-chat">
          <div style={{ fontSize: 40 }}>🤖</div>
          <div>
            <div style={{ fontSize: 18, fontWeight: 600, color: "var(--text)" }}>
              Ask ShopMind anything
            </div>
            <div style={{ marginTop: 4 }}>
              Planner → Researcher → Recommender → Action agents work together behind the scenes.
            </div>
          </div>
          <div className="suggestion-row">
            {SUGGESTIONS.map((s) => (
              <button key={s} className="suggestion-chip" onClick={() => sendMessage(s)}>{s}</button>
            ))}
          </div>
        </div>
      ) : (
        <div className="chat-messages">
          {messages.map((m) => (
            <div key={m.id} className={`msg-row ${m.role}`}>
              <div className="bubble">
                <ReactMarkdown>{m.content}</ReactMarkdown>
                {m.role === "assistant" && m.agent_trace && (
                  <>
                    <span className="trace-toggle" onClick={() => toggleTrace(m.id)}>
                      {openTrace[m.id] ? "▲ hide agent trace" : "▾ show agent trace"}
                    </span>
                    {openTrace[m.id] && (
                      <div className="trace-box">
                        {JSON.stringify(JSON.parse(m.agent_trace), null, 2)}
                      </div>
                    )}
                  </>
                )}
              </div>
            </div>
          ))}
          {loading && (
            <div className="msg-row assistant">
              <div className="bubble">Thinking…</div>
            </div>
          )}
          <div ref={scrollRef} />
        </div>
      )}

      <div className="chat-input-bar">
        <input
          className="input"
          placeholder="Ask me to find, recommend, compare, or buy something..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
        />
        <button className="btn" onClick={() => sendMessage()} disabled={loading}>Send</button>
      </div>
    </div>
  );
}
