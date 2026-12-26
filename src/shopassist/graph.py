
from typing import Literal

from pydantic import BaseModel, Field

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from langgraph.checkpoint.memory import InMemorySaver

from .agents import (
    llm,
    product_agent,
    order_agent,
    returns_agent,
    knowledge_agent
)

# ==========================================
# ROUTING SCHEMA
# ==========================================

class RouteDecision(BaseModel):

    agent: Literal[
        "product",
        "order",
        "returns",
        "knowledge"
    ] = Field(
        description="The specialist agent for the latest customer request"
    )

# ==========================================
# GRAPH STATE
# ==========================================

class ShopAssistState(MessagesState):
    route: str

# ==========================================
# SUPERVISOR ROUTER
# ==========================================

router = llm.with_structured_output(RouteDecision)

def supervisor(state: ShopAssistState):

    messages = state["messages"]

    recent_context = messages[-6:]

    decision = router.invoke([
        SystemMessage(content="""
        You are the ShopAssist Supervisor.

        Your job is to route the customer's latest request.

        Routing rules:

        1. Product questions, product search, prices,
           recommendations, sizes and stock -> product.

        2. Order tracking, delivery status and order
           information -> order.

        3. Returns, return eligibility and refund
           assistance -> returns.

        4. Shipping, payment, store policies and FAQs
           -> knowledge.

        IMPORTANT:

        - Prioritize the latest customer message.
        - Use recent conversation to understand follow-up questions.
        - Do not route based only on old messages.
        - Do not answer the customer yourself.
        - Choose exactly one specialist.
        """),
        *recent_context
    ])

    return {
        "route": decision.agent
    }

# ==========================================
# SPECIALIST EXECUTION
# ==========================================

def run_specialist(agent, state):

    result = agent.invoke({
        "messages": state["messages"]
    })

    response = result["messages"][-1].content

    if isinstance(response, list):
        response = "\n".join(
            block.get("text", "")
            for block in response
            if isinstance(block, dict)
        )

    return {
        "messages": [
            AIMessage(content=str(response))
        ]
    }

def product_node(state: ShopAssistState):
    return run_specialist(product_agent, state)

def order_node(state: ShopAssistState):
    return run_specialist(order_agent, state)

def returns_node(state: ShopAssistState):
    return run_specialist(returns_agent, state)

def knowledge_node(state: ShopAssistState):
    return run_specialist(knowledge_agent, state)

# ==========================================
# CONDITIONAL ROUTING
# ==========================================

def route_agent(state: ShopAssistState):
    return state["route"]

# ==========================================
# BUILD GRAPH
# ==========================================

builder = StateGraph(ShopAssistState)

builder.add_node("supervisor", supervisor)
builder.add_node("product", product_node)
builder.add_node("order", order_node)
builder.add_node("returns", returns_node)
builder.add_node("knowledge", knowledge_node)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route_agent,
    {
        "product": "product",
        "order": "order",
        "returns": "returns",
        "knowledge": "knowledge"
    }
)

builder.add_edge("product", END)
builder.add_edge("order", END)
builder.add_edge("returns", END)
builder.add_edge("knowledge", END)

# ==========================================
# CHECKPOINTING
# ==========================================

checkpointer = InMemorySaver()

shopassist_graph = builder.compile(
    checkpointer=checkpointer
)