# 📊 DBQueryAI  
## AI-Powered Database Question Answering System using RAG

DBQueryAI is an AI-powered system that enables users to ask natural language questions over a relational database and receive accurate, data-grounded answers. The system is built using Retrieval-Augmented Generation (RAG), combining database schema awareness, vector-based retrieval, and large language models to ensure correctness, transparency, and safety.

This project is designed as a final-year academic project and follows real-world software engineering best practices, including secure API key handling and exclusion of sensitive database files from version control.

## 🚀 Features

- Natural language querying over relational databases  
- Schema-aware reasoning across multiple tables  
- Generates SQL queries along with human-readable answers  
- Read-only and safe (SELECT-style reasoning only)  
- Fast inference using Groq-hosted LLaMA models  
- Vector-based retrieval using Qdrant  
- Secure API key management using environment variables  
- Database files excluded from GitHub for security  

## 🏗️ System Architecture

User Query → Retriever (Qdrant Vector DB) → Relevant Database Schema + Data → Groq LLM (RAG) → SQL Query + Final Answer

## 🗂️ Project Structure

DBQueryAI/  
├── DB/  
│   ├── shop.db (ignored in Git)  
│   
├── Rag/  
│   ├── load.py  
│   ├── retriever.py  
│   └── model.py  
├── .env (ignored in Git)  
├── requirements.txt  
└── README.md  

##  Database Information

The project uses a relational SQLite database with the following tables:

Customers table includes customer_id, name, email, phone, city, state, age, and created_at.  
Products table includes product_id, product_name, category, price, and stock_quantity.  
Orders table includes order_id, customer_id, order_date, and order_status.  
Sales table includes sale_id, order_id, product_id, quantity, total_amount, and sale_date.  
Payments table includes payment_id, order_id, payment_method, payment_status, amount, and payment_date.

⚠️ **Note:**  
The actual database file (`shop.db`) is intentionally excluded from the GitHub repository and added to `.gitignore` to avoid sharing sensitive or large data files. Users must provide their own database file with the same schema to run the project.

## 🛠️ Technologies Used

Python 3.11, LangChain, Groq (LLaMA 3), Qdrant Vector Database, Sentence-Transformers, SQLite, python-dotenv.

## 🔐 Environment Setup

Create a `.env` file in the project root directory with the following variables:

GROQ_API_KEY=your_groq_api_key  
QDRANT_API_KEY=your_qdrant_api_key  
QDRANT_URL=https://your-cluster-id.qdrant.io  

Ensure the `.env` file is added to `.gitignore` and is not committed to GitHub.

## 📦 Installation

Install all required dependencies using:

pip install -r requirements.txt

## ▶️ How to Run the Project

Step 1: Place your SQLite database file (`shop.db`) inside the `DB/` directory. Ensure it follows the schema described above.

Step 2: Load the database schema and data into the vector database:

cd Rag  
python load.py  

Step 3: Start querying the system:

python retriever.py  

## 🧪 Sample Queries

Which product is the most expensive?  

## 📌 Example Output

SQL Query:  
SELECT product_name, price FROM products ORDER BY price DESC LIMIT 1;

Answer:  
The most expensive product is Product_7 with a price of 49,634.

## 🛡️ Safety and Reliability

The system does not allow INSERT, UPDATE, or DELETE operations. All responses are generated using retrieved database context, ensuring that answers are grounded in real data and preventing hallucination.

## 🎓 Use Cases

Business analytics, database exploration, educational and academic projects, data analysis assistance, and final-year engineering projects.

## 🗣️ Project Explanation 

DBQueryAI uses Retrieval-Augmented Generation to combine database schema information, real database records, and large language models, enabling accurate and safe natural language querying over relational databases.

## 🌟 Future Enhancements

Natural language to SQL execution engine, FastAPI or web-based chat interface, data visualization dashboards, role-based access control, and support for multiple databases.

