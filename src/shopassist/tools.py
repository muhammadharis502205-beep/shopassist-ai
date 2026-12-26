
from langchain.tools import tool

from .database import (
    search_products as db_search_products,
    check_inventory as db_check_inventory,
    track_order as db_track_order,
    check_return_eligibility as db_check_return,
    search_policy
)


@tool
def search_products(query: str) -> str:
    """Search store products by name or category."""
    return db_search_products(query)


@tool
def check_inventory(product_name: str, size: str = "") -> str:
    """Check real demo inventory for a product and optional size."""
    return db_check_inventory(product_name, size)


@tool
def track_order(order_id: str, email: str) -> str:
    """Retrieve order details after registered email matching."""
    return db_track_order(order_id, email)


@tool
def check_return_eligibility(
    order_id: str,
    email: str,
    unused_condition: bool
) -> str:
    """Check return eligibility after customer and order verification."""
    return db_check_return(
        order_id,
        email,
        unused_condition
    )


@tool
def search_knowledge_base(query: str) -> str:
    """Search store policies and FAQs using ChromaDB semantic retrieval."""
    return search_policy(query)
