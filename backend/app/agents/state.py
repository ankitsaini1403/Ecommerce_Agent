from typing import TypedDict, Any, Optional


class AgentState(TypedDict, total=False):
    # input
    user_id: int
    query: str
    history: list[dict]  # prior chat turns [{"role": .., "content": ..}]

    # planner output
    intent: str            # search | recommend | compare | add_to_cart | order_status | checkout | chit_chat
    keywords: list[str]
    category: Optional[str]
    max_price: Optional[float]
    min_price: Optional[float]
    product_ref: Optional[str]   # product name/id mentioned for cart/compare actions
    plan_steps: list[str]

    # researcher output
    research_results: list[dict]

    # recommender output
    recommendations: list[dict]
    recommend_reason: str

    # action agent output
    action_taken: Optional[str]
    action_result: Optional[dict]

    # final
    final_response: str
    trace: list[dict]   # log of what each agent did, for UI/debug
