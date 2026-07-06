import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../api";
import { useAuth } from "../context/AuthContext";

export default function Dashboard() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [products, setProducts] = useState([]);
  const [conversations, setConversations] = useState([]);
  const [cart, setCart] = useState([]);
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    api.listProducts().then(setProducts).catch(() => {});
    api.listConversations().then(setConversations).catch(() => {});
    api.getCart().then(setCart).catch(() => {});
    api.listOrders().then(setOrders).catch(() => {});
  }, []);

  return (
    <div>
      <div className="page-title">Welcome back{user?.full_name ? `, ${user.full_name}` : ""} 👋</div>
      <div className="page-sub">Here's a quick look at your shopping activity.</div>

      <div className="stat-grid">
        <div className="stat-card">
          <div className="stat-value">{conversations.length}</div>
          <div className="stat-label">Conversations</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{cart.length}</div>
          <div className="stat-label">Items in Cart</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{orders.length}</div>
          <div className="stat-label">Orders Placed</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{products.length}</div>
          <div className="stat-label">Products Available</div>
        </div>
      </div>

      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
        <h3 style={{ margin: 0 }}>Featured Products</h3>
        <button className="btn" onClick={() => navigate("/chat")}>Ask the AI Assistant →</button>
      </div>

      <div className="product-grid">
        {products.slice(0, 8).map((p) => (
          <div className="product-card" key={p.id}>
            <h4>{p.name}</h4>
            <div className="product-meta">{p.brand} · {p.category} · ⭐ {p.rating}</div>
            <div className="product-price">${p.price.toFixed(2)}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
