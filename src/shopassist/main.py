
import logging

import gradio as gr

from langchain_core.messages import HumanMessage

from .graph import shopassist_graph
from .database import initialize_knowledge_base

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

# ==========================================
# CHAT FUNCTION
# ==========================================

def chat(message, history, request: gr.Request):

    if not message or not message.strip():
        return "Please enter a message."

    thread_id = request.session_hash

    try:
        result = shopassist_graph.invoke(
            {
                "messages": [
                    HumanMessage(content=message.strip())
                ]
            },
            config={
                "configurable": {
                    "thread_id": thread_id
                }
            }
        )

        response = result["messages"][-1].content

        if isinstance(response, list):
            response = "\n".join(
                block.get("text", "")
                for block in response
                if isinstance(block, dict)
            )

        return str(response)

    except Exception:
        logger.exception("ShopAssist chat execution failed.")

        return (
            "Sorry, I couldn't process your request. "
            "Please try again."
        )

# ==========================================
# GRADIO INTERFACE
# ==========================================

demo = gr.ChatInterface(
    fn=chat,
    title="ShopAssist AI",
    description=(
        "Your AI-powered Shopify Customer Support Assistant. "
        "Ask about products, inventory, orders and store policies."
    ),
    examples=[
        "Show me available shoes.",
        "Do you have Nike Air Max in size 9?",
        "Check Nike Air Max size 8.",
        "Track order 1001. My email is customer@example.com",
        "What is your shipping policy?",
        "I want to return order 1003. "
        "My email is sara@example.com. "
        "The product is unused."
    ]
)

# ==========================================
# APPLICATION STARTUP
# ==========================================

if __name__ == "__main__":

    initialize_knowledge_base()

    demo.launch()