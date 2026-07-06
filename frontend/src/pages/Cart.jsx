import { useEffect, useState } from "react";
import { api } from "../api";

export default function Cart() {
  const [items, setItems] = useState([]);
  const [msg, setMsg] = useState("");

  function load() {
    api.getCart().then(setItems).catch(() => {});
  }

  useEffect(() => { load(); }, []);

  async function remove(id) {
    await api.removeFromCart(id);
    load();
  }

  const total = items.reduce((sum, i) => sum + i.product.price * i.quantity, 0);

  return (
    <div>
      <div className="page-title">Your Cart</div>
      <div className="page-sub">Items added via chat or browsing show up here.</div>

      {items.length === 0 && <div className="card" style={{ color: "var(--text-dim)" }}>Your cart is empty.</div>}

      {items.map((item) => (
        <div key={item.id} className="cart-item">
          <div>
            <div style={{ fontWeight: 600 }}>{item.product.name}</div>
            <div style={{ fontSize: 12, color: "var(--text-dim)" }}>
              Qty {item.quantity} · ${item.product.price.toFixed(2)} each
            </div>
          </div>
          <button className="btn-ghost" onClick={() => remove(item.id)}>Remove</button>
        </div>
      ))}

      {items.length > 0 && (
        <div className="card" style={{ marginTop: 16, display: "flex", justifyContent: "space-between" }}>
          <strong>Total</strong>
          <strong>${total.toFixed(2)}</strong>
        </div>
      )}
      {msg && <div style={{ marginTop: 10, color: "var(--success)" }}>{msg}</div>}
    </div>
  );
}
