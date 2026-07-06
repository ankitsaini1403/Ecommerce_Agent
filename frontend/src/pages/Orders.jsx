import { useEffect, useState } from "react";
import { api } from "../api";

const STATUS_COLORS = {
  placed: "var(--accent)",
  shipped: "#f5a623",
  delivered: "var(--success)",
  cancelled: "var(--danger)",
};

export default function Orders() {
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    api.listOrders().then(setOrders).catch(() => {});
  }, []);

  return (
    <div>
      <div className="page-title">Your Orders</div>
      <div className="page-sub">Orders placed via the chat assistant's checkout action.</div>

      {orders.length === 0 && <div className="card" style={{ color: "var(--text-dim)" }}>No orders yet.</div>}

      {orders.map((o) => (
        <div key={o.id} className="order-card">
          <div>
            <div style={{ fontWeight: 600 }}>Order #{o.id}</div>
            <div style={{ fontSize: 12, color: "var(--text-dim)", marginTop: 4 }}>
              {new Date(o.created_at).toLocaleString()}
            </div>
          </div>
          <div style={{ textAlign: "right" }}>
            <div className="badge" style={{ color: STATUS_COLORS[o.status], background: "transparent", border: `1px solid ${STATUS_COLORS[o.status]}` }}>
              {o.status}
            </div>
            <div style={{ marginTop: 6, fontWeight: 700 }}>${o.total.toFixed(2)}</div>
          </div>
        </div>
      ))}
    </div>
  );
}
