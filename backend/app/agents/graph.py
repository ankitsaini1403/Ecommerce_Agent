from sqlalchemy.orm import Session
from langgraph.graph import StateGraph, END

from app.agents.state import AgentState
from app.agents.planner import planner_node
from app.agents.researcher import make_researcher_node
from app.agents.recommender import make_recommender_node
from app.agents.action import make_action_node
from app.agents.responder import responder_node


def route_after_planner(state: AgentState) -> str:
    intent = state.get("intent")
    if intent in ("search", "recommend", "compare"):
        return "researcher"
    if intent in ("add_to_cart", "checkout", "order_status"):
        return "action"
    return "responder"  # chit_chat


def route_after_researcher(state: AgentState) -> str:
    if state.get("intent") == "recommend":
        return "recommender"
    return "responder"


def build_graph(db: Session):
    """Builds a fresh compiled LangGraph app bound to the given DB session."""
    researcher_node = make_researcher_node(db)
    recommender_node = make_recommender_node(db)
    action_node = make_action_node(db)

    graph = StateGraph(AgentState)
    graph.add_node("planner", planner_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("recommender", recommender_node)
    graph.add_node("action", action_node)
    graph.add_node("responder", responder_node)

    graph.set_entry_point("planner")
    graph.add_conditional_edges("planner", route_after_planner,
                                 {"researcher": "researcher", "action": "action", "responder": "responder"})
    graph.add_conditional_edges("researcher", route_after_researcher,
                                 {"recommender": "recommender", "responder": "responder"})
    graph.add_edge("recommender", "responder")
    graph.add_edge("action", "responder")
    graph.add_edge("responder", END)

    return graph.compile()


def run_agent(db: Session, user_id: int, query: str, history: list[dict] | None = None) -> AgentState:
    app = build_graph(db)
    initial_state: AgentState = {
        "user_id": user_id,
        "query": query,
        "history": history or [],
        "trace": [],
    }
    final_state = app.invoke(initial_state)
    return final_state
