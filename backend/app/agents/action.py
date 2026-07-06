from sqlalchemy.orm import Session
from sqlalchemy import or_
from app import models
from app.agents.state import AgentState


def _find_product(db: Session, ref: str | None):
    if not ref:
        return None
    return (
        db.query(models.Product)
        .filter(or_(models.Product.name.ilike(f"%{ref}%"), models.Product.category.ilike(f"%{ref}%")))
        .order_by(models.Product.rating.desc())
        .first()
    )


def make_action_node(db: Session):
    def action_node(state: AgentState) -> AgentState:
        intent = state.get("intent")
        user_id = state["user_id"]

        if intent == "add_to_cart":
            product = _find_product(db, state.get("product_ref"))
            if not product:
                state["action_taken"] = "add_to_cart_failed"
                state["action_result"] = {"error": "Product not found"}
            else:
                item = models.CartItem(user_id=user_id, product_id=product.id, quantity=1)
                db.add(item)
                db.commit()
                db.refresh(item)
                state["action_taken"] = "add_to_cart"
                state["action_result"] = {
                    "product": product.name, "price": product.price, "cart_item_id": item.id
                }

        elif intent == "checkout":
            cart_items = db.query(models.CartItem).filter(models.CartItem.user_id == user_id).all()
            if not cart_items:
                state["action_taken"] = "checkout_failed"
                state["action_result"] = {"error": "Cart is empty"}
            else:
                total = sum(ci.product.price * ci.quantity for ci in cart_items)
                order = models.Order(user_id=user_id, status="placed", total=total)
                db.add(order)
                db.flush()
                for ci in cart_items:
                    db.add(models.OrderItem(
                        order_id=order.id, product_id=ci.product_id,
                        quantity=ci.quantity, price_at_purchase=ci.product.price
                    ))
                    db.delete(ci)
                db.commit()
                state["action_taken"] = "checkout"
                state["action_result"] = {"order_id": order.id, "total": total, "status": order.status}

        elif intent == "order_status":
            order = (
                db.query(models.Order)
                .filter(models.Order.user_id == user_id)
                .order_by(models.Order.created_at.desc())
                .first()
            )
            if not order:
                state["action_taken"] = "order_status_none"
                state["action_result"] = {"error": "No orders found"}
            else:
                state["action_taken"] = "order_status"
                state["action_result"] = {
                    "order_id": order.id, "status": order.status, "total": order.total
                }
        else:
            state["action_taken"] = None
            state["action_result"] = None

        if state.get("action_taken"):
            state.setdefault("trace", []).append({
                "agent": "action", "output": {
                    "action": state["action_taken"], "result": state["action_result"]
                }
            })
        return state
    return action_node
