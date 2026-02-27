🎓 Multi-School SQL RAG Chat Application

An AI-powered SQL RAG (Retrieval-Augmented Generation) Chat Application built using Streamlit, SQLite, and Groq LLM (Llama 3.3).

This system allows users to ask natural language questions about multiple school databases.
The application automatically detects the school mentioned in the query, generates secure SQL queries, executes them, and returns both:

📊 Structured table results

📝 Clear natural language summaries

🚀 Features

✅ Natural Language → SQL Conversion using LLM

✅ Automatic School Detection (Multi-School Support)

✅ Secure SQL Execution (Only SELECT allowed)

✅ Dynamic Schema Extraction

✅ Multi-table JOIN Support

✅ Result Display in Table + Natural Language Summary

✅ SQL Injection Protection

✅ Optional Generated SQL Viewer

✅ Clean Professional UI (Streamlit)

🏗️ Architecture

User Question
⬇
School Detection
⬇
LLM Generates SQL
⬇
System Injects school_id Filter
⬇
SQL Safety Validation
⬇
Execute Query (SQLite)
⬇
LLM Converts Result → Natural Language
⬇
Display Summary + Table

🗄️ Database Design

The system supports multiple schools with proper relational modeling.

Tables:

schools

departments

teachers

students

courses

enrollments

attendance

exams

results

All major tables contain school_id for multi-tenant isolation.

🧠 Example Queries

You can ask:

Show all students in RV College

List computer science students in SIT Tumkur

Show attendance of students in RV College

Display exam results for SIT Tumkur

List teachers in SIT Tumkur

🔒 Security Measures

Only SELECT queries allowed

Automatic removal of unsafe SQL

Forbidden keywords blocked:

DROP

DELETE

UPDATE

INSERT

ALTER

TRUNCATE

School isolation enforced programmatically

No direct database exposure

🛠️ Tech Stack

Python

Streamlit

SQLite

Pandas

Groq API

Llama 3.3 LLM

dotenv

📦 Installation
1️⃣ Clone Repository
git clone https://github.com/your-username/sql-rag-app.git
cd sql-rag-app
2️⃣ Create Virtual Environment
python -m venv .venv

Activate:

Windows:

.venv\Scripts\activate

Mac/Linux:

source .venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Add Environment Variable

Create .env file:

GROQ_API_KEY=your_api_key_here
5️⃣ Create Database
python create_db.py
6️⃣ Run Application
streamlit run app.py

Open:

http://localhost:8501
📁 Project Structure
sql-rag-app/
│
├── app.py
├── create_db.py
├── requirements.txt
├── .gitignore
└── README.md
🎯 Key Learning Outcomes

Built a full end-to-end SQL RAG system

Integrated LLM for dynamic query generation

Implemented multi-tenant database filtering

Enforced SQL safety validation

Designed production-style query injection control

Combined structured SQL with conversational AI

📌 Future Improvements

Add charts and analytics dashboard

Role-based access control

Cross-school comparison queries

Deployment on Streamlit Cloud

Add authentication layer

Add embeddings-based school detection

👨‍💻 Author

Darshan H D
MCA Student | AI/ML Enthusiast
AI/ML Intern
