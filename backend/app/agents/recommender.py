from sqlalchemy.orm import Session
from app import models
from app.agents.state import AgentState


def _past_categories(db: Session, user_id: int) -> set[str]:
    order_items = (
        db.query(models.Product.category)
        .join(models.OrderItem, models.OrderItem.product_id == models.Product.id)
        .join(models.Order, models.Order.id == models.OrderItem.order_id)
        .filter(models.Order.user_id == user_id)
        .all()
    )
    return {c[0] for c in order_items if c[0]}


def make_recommender_node(db: Session):
    def recommender_node(state: AgentState) -> AgentState:
        if state.get("intent") not in ("search", "recommend"):
            state["recommendations"] = []
            return state

        candidates = state.get("research_results", [])
        if not candidates:
            state["recommendations"] = []
            return state

        preferred_categories = _past_categories(db, state["user_id"])

        def score(p: dict) -> float:
            s = p.get("rating", 0) * 2
            s += min(p.get("stock", 0), 50) / 50.0  # in-stock boost, capped
            if p.get("category") in preferred_categories:
                s += 1.5  # personalization boost from purchase history
            return s

        ranked = sorted(candidates, key=score, reverse=True)
        top = ranked[:5]
        state["recommendations"] = top

        if preferred_categories & {p["category"] for p in top}:
            reason = "Ranked by rating, availability, and your past purchase history."
        else:
            reason = "Ranked by customer rating and availability."
        state["recommend_reason"] = reason

        state.setdefault("trace", []).append({
            "agent": "recommender",
            "output": {"top_products": [p["name"] for p in top], "reason": reason}
        })
        return state
    return recommender_node
