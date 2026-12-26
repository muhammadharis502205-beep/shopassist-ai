# ShopAssist AI 🛍️
### AI-Powered E-Commerce Customer Support Assistant

![ShopAssist AI Demo](demo.jpeg)

ShopAssist AI is an AI-powered customer support assistant designed for e-commerce and Shopify stores. It uses **Cohere LLM, LangGraph, ChromaDB, RAG, and Gradio** to help customers with product discovery, inventory availability, order tracking, return eligibility, and store policies.

The project follows a modular, multi-agent architecture in which a LangGraph Supervisor routes customer queries to specialized AI agents.

> **Project Status:** Development MVP  
> **Purpose:** AI Agent Engineering Portfolio Project

---

## 🚀 Features

### 1. Multi-Agent Architecture
- LangGraph Supervisor for intelligent query routing.
- Specialized agents for different customer support tasks.
- Separate tools and responsibilities for each agent.

### 2. Product Agent
- Search products by name and category.
- Retrieve product information.
- Check size-specific inventory.
- Identify unavailable sizes and products.

### 3. Order Agent
- Track customer orders.
- Verify customers using order ID and email.
- Retrieve order status and tracking information.
- Display estimated delivery information.

### 4. Returns Agent
- Check return eligibility.
- Verify customer order details.
- Validate delivery status.
- Check the 30-day return window.
- Verify product condition.

*Note: The current implementation checks return eligibility only. It does not create return requests or process refunds.*

### 5. Knowledge Agent (RAG)
- Retrieve information from store policy documents.
- Use Sentence Transformers for text embeddings.
- Store and retrieve document vectors through ChromaDB.
- Answer questions about shipping, returns, refunds, and payments.

### 6. Conversation Management
- LangGraph conversation state management.
- In-memory checkpointing.
- Session-based conversation handling.

### 7. Gradio Chat Interface
- Interactive customer support chatbot.
- Example customer queries.
- User-friendly chat interface.

---

## 🏗️ System Architecture

```text
                 Customer
                    |
                    v
              Gradio Chat UI
                    |
                    v
             LangGraph Graph
                    |
                    v
                Supervisor
                    |
          +---------+----------+
          |         |          |
          v         v          v
       Product    Order      Returns
       Agent      Agent      Agent
          |         |          |
          v         v          v
       Product    Order     Eligibility
       Tools      Tools      Tool
          |
          +----------------------+
                                 |
                                 v
                           Knowledge Agent
                                 |
                                 v
                           RAG Pipeline
                                 |
                                 v
                              ChromaDB
                                 |
                                 v
                           Store Policies
                                 |
                                 v
                          Final Response
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Cohere API | Large Language Model |
| LangGraph | Multi-agent orchestration |
| LangChain | Agent and tool integration |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| Gradio | Chat user interface |
| Pydantic | Structured data validation |
| Pytest | Unit testing |
| Python-dotenv | Environment configuration |

---

## 📁 Project Structure

```text
shopassist-ai/
│
├── data/
│   └── chroma_db/
│
├── src/
│   └── shopassist/
│       ├── __init__.py
│       ├── config.py
│       ├── database.py
│       ├── tools.py
│       ├── agents.py
│       ├── graph.py
│       └── main.py
│
├── tests/
│   └── test_tools.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.13+
- Git
- Cohere API key

### 1. Clone the Repository

```bash
git clone https://github.com/muhammadharis502205-beep/shopassist-ai.git
cd shopassist-ai
```

### 2. Create Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
COHERE_API_KEY=your_cohere_api_key
MODEL_NAME=command-a-03-2025
CHROMA_PATH=./data/chroma_db
```

Replace the placeholder with your actual Cohere API key.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 5. Run the Application

From the project root:

```powershell
python -m src.shopassist.main
```

The Gradio interface will be available at:

```text
http://127.0.0.1:7860
```

---

## 🧪 Testing

Run the unit test suite:

```powershell
python -m pytest -v
```

### Current Test Results

| Test Category | Tests | Status |
|---|---:|---|
| Product Search | 2 | Passed |
| Inventory Checking | 3 | Passed |
| Order Verification | 3 | Passed |
| Return Eligibility | 4 | Passed |
| **Total** | **12** | **12 Passed** |

Latest recorded test result:

```text
12 passed in 3.79s
```

These tests cover database and tool functionality. Full agent workflow and external API integration tests are still required.

---

## 💬 Example Queries

Customers can interact with ShopAssist AI using natural language.

**Product Search**
```text
Show me available shoes.
```

**Inventory Checking**
```text
Do you have Nike Air Max in size 9?
```

**Order Tracking**
```text
Track order 1001.
My email is customer@example.com
```

**Shipping Policy**
```text
What is your shipping policy?
```

**Return Eligibility**
```text
I want to return order 1003.
My email is sara@example.com.
The product is unused.
```

---

## 📊 Project Implementation Status

| Feature | Status |
|---|---|
| Cohere API Integration | Implemented |
| LangGraph Supervisor | Implemented |
| Product Agent | Implemented |
| Order Agent | Implemented |
| Returns Agent | Partially Implemented |
| Knowledge Agent | Implemented |
| ChromaDB + Basic RAG | Implemented |
| In-Memory Checkpointing | Implemented |
| Gradio Interface | Implemented |
| Basic Unit Tests | 12 Passed |
| Real Shopify API | Pending |
| MCP Integration | Pending |
| PostgreSQL Persistence | Pending |
| Human Support Dashboard | Pending |
| Production Deployment | Pending |

---

## ⚠️ Current Limitations

This project is currently a development MVP.

- Product and order data use mock database records.
- Customer email matching is demonstration-level verification, not secure authentication.
- Return functionality checks eligibility only.
- Refund processing is not implemented.
- Conversation checkpointing uses in-memory storage and does not provide durable persistence.
- RAG retrieval and agent workflows require further evaluation.
- Real Shopify integration is not implemented.

---

## 🔮 Future Roadmap

The following features are planned for future development:

1. Real Shopify GraphQL Admin API integration.
2. MCP server and tool integration.
3. PostgreSQL for persistent application data.
4. Human support dashboard and agent handoff.
5. Production cloud deployment.
6. Advanced RAG evaluation and monitoring.
7. Comprehensive agent integration testing.

---

## 👨‍💻 Project Purpose

ShopAssist AI is being developed as a practical portfolio project to explore real-world applications of:

- Agentic AI
- Multi-agent systems
- LangGraph orchestration
- Retrieval-Augmented Generation (RAG)
- LLM tool calling
- AI-powered customer support automation

**Built with Python, Cohere, LangGraph, ChromaDB, and Gradio.**

---

## 📄 License

This project is currently developed for learning, experimentation, and portfolio demonstration. Add an appropriate open-source license before permitting external reuse.
