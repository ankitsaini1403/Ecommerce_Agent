from app.agents.state import AgentState
from app.agents.llm import ask_llm, llm_available


def _format_products(products: list[dict]) -> str:
    lines = []
    for p in products[:5]:
        lines.append(f"- **{p['name']}** ({p['brand']}, {p['category']}) — ${p['price']:.2f}, rating {p['rating']}/5")
    return "\n".join(lines)


def _fallback_response(state: AgentState) -> str:
    intent = state.get("intent")

    if intent == "chit_chat":
        return "Hi! I'm your shopping assistant. Ask me to find products, get recommendations, compare items, or manage your cart and orders."

    if intent == "recommend":
        recs = state.get("recommendations", [])
        if not recs:
            return "I couldn't find good matches for that. Could you tell me more about what you're looking for (category, budget)?"
        reason = state.get("recommend_reason", "")
        return f"Here are my top picks for you:\n\n{_format_products(recs)}\n\n_{reason}_"

    if intent == "search":
        results = state.get("research_results", [])
        if not results:
            return "I couldn't find any products matching that. Try a different keyword or category."
        return f"Here's what I found:\n\n{_format_products(results)}"

    if intent == "compare":
        results = state.get("research_results", [])
        if len(results) < 2:
            return "I need at least two matching products to compare — could you be more specific?"
        a, b = results[0], results[1]
        return (
            f"**{a['name']}** — ${a['price']:.2f}, rating {a['rating']}/5, stock {a['stock']}\n"
            f"**{b['name']}** — ${b['price']:.2f}, rating {b['rating']}/5, stock {b['stock']}\n\n"
            f"{'The first option is cheaper.' if a['price'] < b['price'] else 'The second option is cheaper.'} "
            f"{'The first has a higher rating.' if a['rating'] > b['rating'] else 'The second has a higher rating.'}"
        )

    if intent == "add_to_cart":
        result = state.get("action_result", {})
        if "error" in result:
            return f"Sorry, I couldn't add that to your cart: {result['error']}."
        return f"Added **{result['product']}** (${result['price']:.2f}) to your cart."

    if intent == "checkout":
        result = state.get("action_result", {})
        if "error" in result:
            return f"Couldn't complete checkout: {result['error']}."
        return f"Order #{result['order_id']} placed successfully. Total: ${result['total']:.2f}. Status: {result['status']}."

    if intent == "order_status":
        result = state.get("action_result", {})
        if "error" in result:
            return "You don't have any orders yet."
        return f"Your most recent order #{result['order_id']} is **{result['status']}** — total ${result['total']:.2f}."

    return "I'm not sure how to help with that yet — try asking me to search, recommend, compare, or manage your cart."


def responder_node(state: AgentState) -> AgentState:
    reply = None
    if llm_available():
        context = {
            "intent": state.get("intent"),
            "research_results": state.get("research_results", [])[:5],
            "recommendations": state.get("recommendations", [])[:5],
            "action_taken": state.get("action_taken"),
            "action_result": state.get("action_result"),
        }
        reply = ask_llm(
            "You are a friendly, concise e-commerce shopping assistant. "
            "Given the structured agent output as JSON, write a short, natural reply to the user's "
            "original message. Use markdown for product lists. Do not invent products or prices "
            "not present in the data.",
            f"User message: {state['query']}\nAgent data: {context}"
        )

    if not reply:
        reply = _fallback_response(state)

    state["final_response"] = reply
    state.setdefault("trace", []).append({"agent": "responder", "output": {"reply_preview": reply[:120]}})
    return state
