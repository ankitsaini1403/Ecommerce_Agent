import re
from app.agents.state import AgentState
from app.agents.llm import ask_llm_json, llm_available

CATEGORY_WORDS = [
    "laptop", "phone", "smartphone", "headphone", "headphones", "shoe", "shoes",
    "watch", "camera", "tablet", "tv", "television", "speaker", "keyboard",
    "mouse", "monitor", "backpack", "bag", "jacket", "shirt", "book",
]

INTENT_PATTERNS = {
    "add_to_cart": [r"add .* to (my )?cart", r"buy ", r"purchase "],
    "checkout": [r"checkout", r"place (my )?order", r"complete (my )?order"],
    "order_status": [r"order status", r"track (my )?order", r"where is my order"],
    "compare": [r"compare", r"vs\.?|versus", r"difference between"],
    "recommend": [r"recommend", r"suggest", r"best .* for", r"which .* should i"],
}

SYSTEM_PROMPT = """You are a planning agent for an e-commerce assistant.
Given the user's message, output ONLY a JSON object with keys:
intent (one of: search, recommend, compare, add_to_cart, checkout, order_status, chit_chat),
keywords (list of product-related keywords),
category (string or null),
min_price (number or null),
max_price (number or null),
product_ref (string or null - a product name mentioned for cart/compare/checkout actions),
plan_steps (short list of steps the system should take).
No prose, just JSON."""


def _rule_based_plan(query: str) -> dict:
    q = query.lower()

    intent = "search"
    for name, patterns in INTENT_PATTERNS.items():
        if any(re.search(p, q) for p in patterns):
            intent = name
            break
    else:
        if not any(w in q for w in CATEGORY_WORDS) and "?" in q or len(q.split()) < 3:
            pass

    if intent == "search" and not any(w in q for w in CATEGORY_WORDS) and len(q.split()) <= 2:
        intent = "chit_chat"

    category = next((w for w in CATEGORY_WORDS if w in q), None)

    price_matches = re.findall(r"(?:under|below|less than)\s*\$?(\d+(?:\.\d+)?)", q)
    max_price = float(price_matches[0]) if price_matches else None
    price_range = re.findall(r"\$?(\d+(?:\.\d+)?)\s*(?:-|to)\s*\$?(\d+(?:\.\d+)?)", q)
    min_price = None
    if price_range:
        min_price, max_price = float(price_range[0][0]), float(price_range[0][1])

    stopwords = {"a", "the", "for", "me", "my", "of", "to", "in", "under", "with",
                 "please", "find", "show", "search", "i", "want", "need", "some",
                 "recommend", "suggest", "best", "buy", "add", "cart"}
    keywords = [w for w in re.findall(r"[a-zA-Z]+", q) if w not in stopwords and len(w) > 2]

    product_ref = None
    if intent in ("add_to_cart", "compare", "checkout"):
        product_ref = category or (keywords[0] if keywords else None)

    plan_steps = {
        "search": ["research: find matching products", "respond with results"],
        "recommend": ["research: gather candidate products", "recommend: rank & personalize", "respond"],
        "compare": ["research: fetch products to compare", "respond with comparison"],
        "add_to_cart": ["action: add item to cart", "respond with confirmation"],
        "checkout": ["action: place order from cart", "respond with confirmation"],
        "order_status": ["action: look up recent orders", "respond with status"],
        "chit_chat": ["respond conversationally"],
    }[intent]

    return {
        "intent": intent,
        "keywords": keywords,
        "category": category,
        "min_price": min_price,
        "max_price": max_price,
        "product_ref": product_ref,
        "plan_steps": plan_steps,
    }


def planner_node(state: AgentState) -> AgentState:
    query = state["query"]
    plan = None
    if llm_available():
        plan = ask_llm_json(SYSTEM_PROMPT, query)

    if not plan:
        plan = _rule_based_plan(query)

    state["intent"] = plan.get("intent", "search")
    state["keywords"] = plan.get("keywords", [])
    state["category"] = plan.get("category")
    state["min_price"] = plan.get("min_price")
    state["max_price"] = plan.get("max_price")
    state["product_ref"] = plan.get("product_ref")
    state["plan_steps"] = plan.get("plan_steps", [])

    state.setdefault("trace", []).append({
        "agent": "planner",
        "output": {k: plan.get(k) for k in
                   ("intent", "keywords", "category", "min_price", "max_price", "plan_steps")}
    })
    return state
