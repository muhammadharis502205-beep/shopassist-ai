
import json
from datetime import date

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

from .config import CHROMA_PATH


# ==========================================
# MOCK SHOPIFY PRODUCTS
# ==========================================

PRODUCTS = [
    {
        "id": "P101",
        "name": "Nike Air Max",
        "category": "Shoes",
        "price": 120,
        "colors": ["Black", "White"],
        "stock_by_size": {
            "8": 5,
            "9": 0,
            "10": 6,
            "11": 4
        }
    },
    {
        "id": "P102",
        "name": "Adidas Ultraboost",
        "category": "Shoes",
        "price": 150,
        "colors": ["Black", "Blue"],
        "stock_by_size": {
            "8": 2,
            "9": 3,
            "10": 3
        }
    },
    {
        "id": "P103",
        "name": "Puma Hoodie",
        "category": "Clothing",
        "price": 65,
        "colors": ["Grey", "Black"],
        "stock_by_size": {
            "S": 5,
            "M": 8,
            "L": 4,
            "XL": 3
        }
    }
]


# ==========================================
# MOCK SHOPIFY ORDERS
# ==========================================

ORDERS = {
    "1001": {
        "email": "customer@example.com",
        "status": "Shipped",
        "tracking": "TRK123456",
        "estimated_delivery": "2026-12-29",
        "delivered_at": None,
        "items": ["Nike Air Max"]
    },
    "1002": {
        "email": "alex@example.com",
        "status": "Processing",
        "tracking": None,
        "estimated_delivery": "2026-12-31",
        "delivered_at": None,
        "items": ["Puma Hoodie"]
    },
    "1003": {
        "email": "sara@example.com",
        "status": "Delivered",
        "tracking": "TRK987654",
        "estimated_delivery": "2026-12-20",
        "delivered_at": "2026-12-20",
        "items": ["Adidas Ultraboost"]
    }
}


# ==========================================
# STORE POLICIES
# ==========================================

POLICIES = [
    Document(
        id="shipping-policy",
        page_content=(
            "Standard shipping takes 3-5 business days. "
            "Express shipping takes 1-2 business days. "
            "Free shipping is available on orders above $100."
        ),
        metadata={"category": "shipping"}
    ),
    Document(
        id="return-policy",
        page_content=(
            "Customers can request returns within 30 days "
            "after delivery. Products must be unused and "
            "in original condition."
        ),
        metadata={"category": "returns"}
    ),
    Document(
        id="refund-policy",
        page_content=(
            "Approved refunds are processed within 5-7 "
            "business days and sent to the original payment method."
        ),
        metadata={"category": "refunds"}
    ),
    Document(
        id="payment-policy",
        page_content=(
            "The store accepts credit cards, debit cards and PayPal."
        ),
        metadata={"category": "payments"}
    )
]


# ==========================================
# CHROMADB INITIALIZATION
# ==========================================

_embeddings = None
_vectorstore = None


def initialize_knowledge_base():

    global _embeddings, _vectorstore

    if _vectorstore is not None:
        return _vectorstore

    _embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    _vectorstore = Chroma(
        collection_name="shopassist_policies",
        persist_directory=str(CHROMA_PATH),
        embedding_function=_embeddings
    )

    existing_ids = set(
        _vectorstore.get()["ids"]
    )

    new_documents = [
        doc for doc in POLICIES
        if doc.id not in existing_ids
    ]

    if new_documents:
        _vectorstore.add_documents(
            documents=new_documents,
            ids=[doc.id for doc in new_documents]
        )

    return _vectorstore


def search_policy(query: str) -> str:

    vectorstore = initialize_knowledge_base()

    results = vectorstore.similarity_search(
        query,
        k=3
    )

    if not results:
        return "No relevant store policy was found."

    return "\n\n".join(
        f"Category: {doc.metadata['category']}\n"
        f"Policy: {doc.page_content}"
        for doc in results
    )


# ==========================================
# PRODUCT OPERATIONS
# ==========================================

def search_products(query: str) -> str:

    matches = [
        product for product in PRODUCTS
        if query.lower() in product["name"].lower()
        or query.lower() in product["category"].lower()
    ]

    if not matches:
        return "No matching products found."

    return json.dumps(matches, indent=2)


def check_inventory(product_name: str, size: str = "") -> str:

    for product in PRODUCTS:

        if product_name.lower() in product["name"].lower():

            inventory = product["stock_by_size"]

            if size:
                stock = inventory.get(size.upper(), 0)

                return json.dumps({
                    "product": product["name"],
                    "requested_size": size,
                    "stock": stock,
                    "available": stock > 0
                })

            return json.dumps({
                "product": product["name"],
                "stock_by_size": inventory,
                "total_stock": sum(inventory.values()),
                "available_sizes": [
                    size for size, stock in inventory.items()
                    if stock > 0
                ]
            })

    return "Product not found."


# ==========================================
# ORDER OPERATIONS
# ==========================================

def track_order(order_id: str, email: str) -> str:

    order = ORDERS.get(order_id)

    if not order:
        return "Order not found."

    if order["email"].strip().lower() != email.strip().lower():
        return "Customer verification failed."

    return json.dumps({
        "order_id": order_id,
        "status": order["status"],
        "tracking": order["tracking"],
        "estimated_delivery": order["estimated_delivery"],
        "items": order["items"]
    }, indent=2)


# ==========================================
# RETURN ELIGIBILITY
# ==========================================

def check_return_eligibility(
    order_id: str,
    email: str,
    unused_condition: bool
) -> str:

    order = ORDERS.get(order_id)

    if not order:
        return "Order not found."

    if order["email"].strip().lower() != email.strip().lower():
        return "Customer verification failed."

    if order["status"].lower() != "delivered":
        return "Return is only available after delivery."

    delivered_at = order.get("delivered_at")

    if not delivered_at:
        return "Delivery date is unavailable. Contact human support."

    delivered_date = date.fromisoformat(delivered_at)
    today = date.today()

    days_since_delivery = (today - delivered_date).days

    if days_since_delivery < 0:
        return "Invalid delivery date."

    if days_since_delivery > 30:
        return "Return window has expired."

    if not unused_condition:
        return "Product condition does not meet the return policy."

    return json.dumps({
        "order_id": order_id,
        "eligible": True,
        "days_since_delivery": days_since_delivery,
        "message": (
            "Order meets the demo return eligibility criteria. "
            "Actual return processing requires human support."
        )
    }, indent=2)
