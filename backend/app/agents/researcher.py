from sqlalchemy.orm import Session
from sqlalchemy import or_
from app import models
from app.agents.state import AgentState


def _product_to_dict(p: models.Product) -> dict:
    return {
        "id": p.id, "name": p.name, "category": p.category, "brand": p.brand,
        "price": p.price, "rating": p.rating, "stock": p.stock,
        "description": p.description, "tags": p.tags,
    }


def make_researcher_node(db: Session):
    def researcher_node(state: AgentState) -> AgentState:
        if state.get("intent") not in ("search", "recommend", "compare"):
            state["research_results"] = []
            return state

        query = db.query(models.Product)
        category = state.get("category")
        keywords = state.get("keywords") or []
        min_price, max_price = state.get("min_price"), state.get("max_price")

        if category:
            # Prefer a strict category match first to avoid noisy tag cross-matches
            strict = query.filter(models.Product.category.ilike(f"%{category}%"))
            if strict.count() > 0:
                query = strict
            else:
                query = query.filter(or_(
                    models.Product.name.ilike(f"%{category}%"),
                    models.Product.tags.ilike(f"%{category}%"),
                ))
        elif keywords:
            conditions = []
            for kw in keywords:
                conditions.append(models.Product.name.ilike(f"%{kw}%"))
                conditions.append(models.Product.tags.ilike(f"%{kw}%"))
                conditions.append(models.Product.description.ilike(f"%{kw}%"))
                conditions.append(models.Product.category.ilike(f"%{kw}%"))
            query = query.filter(or_(*conditions))

        if min_price is not None:
            query = query.filter(models.Product.price >= min_price)
        if max_price is not None:
            query = query.filter(models.Product.price <= max_price)

        results = query.order_by(models.Product.rating.desc()).limit(20).all()

        # fallback: if nothing found with strict filters, broaden to category-only or all top rated
        if not results and keywords:
            results = db.query(models.Product).order_by(models.Product.rating.desc()).limit(10).all()

        products = [_product_to_dict(p) for p in results]
        state["research_results"] = products
        state.setdefault("trace", []).append({
            "agent": "researcher",
            "output": {"found": len(products), "filters": {
                "category": category, "keywords": keywords,
                "min_price": min_price, "max_price": max_price
            }}
        })
        return state
    return researcher_node
