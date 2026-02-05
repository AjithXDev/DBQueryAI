import sqlite3
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
import os
from dotenv import load_dotenv

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

conn = sqlite3.connect("../DB/shop.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM Customers")
customers = cursor.fetchall()

cursor.execute("SELECT * FROM Products")
products = cursor.fetchall()

cursor.execute("SELECT * FROM Orders")
orders = cursor.fetchall()

cursor.execute("SELECT * FROM Sales")
sales = cursor.fetchall()

cursor.execute("SELECT * FROM Payments")
payments = cursor.fetchall()

conn.close()

docs = [
    Document(
        page_content=f"""
Customers table schema:
- customer_id: unique identifier for each customer
- name: customer name
- email: customer email address
- phone: customer phone number
- city: city where the customer lives
- state: state
- age: customer age
- created_at: account creation timestamp

Customers table data:
{customers}
""",
        metadata={"table": "customers"}
    ),

    Document(
        page_content=f"""
Products table schema:
- product_id: unique identifier for each product
- product_name: name of the product
- category: product category
- price: product price
- stock_quantity: available stock

Products table data:
{products}
""",
        metadata={"table": "products"}
    ),

    Document(
        page_content=f"""
Orders table schema:
- order_id: unique identifier for each order
- customer_id: ID of the customer who placed the order
- order_date: date when the order was placed
- order_status: current status of the order

Orders table data:
{orders}
""",
        metadata={"table": "orders"}
    ),

    Document(
        page_content=f"""
Sales table schema:
- sale_id: unique identifier for each sale
- order_id: related order ID
- product_id: product sold
- quantity: quantity sold
- total_amount: total sale value
- sale_date: date of sale

Sales table data:
{sales}
""",
        metadata={"table": "sales"}
    ),

    Document(
        page_content=f"""
Payments table schema:
- payment_id: unique identifier for each payment
- order_id: related order ID
- payment_method: method used for payment
- payment_status: success or failure
- payment_date: date of payment
- amount: paid amount

Payments table data:
{payments}
""",
        metadata={"table": "payments"}
    ),
]

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


qdrant = QdrantVectorStore.from_documents(
    docs,
    embedding=embeddings,
    url=QDRANT_URL, 
    api_key=QDRANT_API_KEY,
    collection_name="Database_Documents",
)

print("✅ Documents embedded & stored in Qdrant")

"""
url=
api_key="""