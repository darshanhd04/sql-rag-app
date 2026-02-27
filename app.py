# app.py

import streamlit as st
import sqlite3
import os
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

# LOAD ENV

load_dotenv()

# CONFIG

st.set_page_config(page_title="Smart SQL RAG Assistant", layout="wide")

MODEL_NAME = "llama-3.3-70b-versatile"
DB_PATH = "school.db"

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []

if "show_sql" not in st.session_state:
    st.session_state.show_sql = False

# SQL SAFETY CHECK

def is_safe_query(query: str) -> bool:
    query = query.strip().upper()
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE", ";"]

    if not query.startswith("SELECT"):
        return False

    if any(word in query for word in forbidden):
        return False

    return True

# INTENT DETECTION

def detect_intent(question: str) -> str:

    prompt = f"""
    Determine if this question requires querying a school database.

    If it involves students, teachers, schools, departments, courses,
    results, exams, or attendance → return DATABASE

    If it is general knowledge or unrelated → return GENERAL

    Question: {question}

    Respond with only one word: DATABASE or GENERAL
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip().upper()

# GENERAL LLM ANSWER

def general_answer(question: str) -> str:

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": question}],
        temperature=0.5
    )

    return response.choices[0].message.content.strip()

# GENERATE SQL

def generate_sql(question: str) -> str:

    schema = """
    Tables:

    schools(school_id, school_name)
    departments(dept_id, dept_name, school_id)
    teachers(teacher_id, name, email, dept_id, school_id)
    students(student_id, name, email, dept_id, year, school_id)
    courses(course_id, course_name, dept_id, teacher_id, school_id)
    enrollments(enrollment_id, student_id, course_id)
    attendance(attendance_id, student_id, course_id, percentage)
    exams(exam_id, course_id, exam_date)
    results(result_id, student_id, exam_id, marks)
    """

    system_prompt = f"""
    You are an expert SQLite query generator.

    STRICT RULES:
    - Return ONLY valid SQLite SELECT query.
    - Use only tables and columns provided.
    - If question cannot be answered using schema, return: SELECT 'NOT_POSSIBLE';
    - No explanations.
    - No markdown.
    - Never generate INSERT, UPDATE, DELETE, DROP.

    {schema}
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0
    )

    sql_query = response.choices[0].message.content.strip()
    sql_query = sql_query.replace("```", "")

    return sql_query

# FORMAT ANSWER

def format_answer(question: str, df: pd.DataFrame) -> str:

    if df.empty:
        return "No records found in the database."

    table_string = df.to_string(index=False)

    prompt = f"""
    User Question:
    {question}

    SQL Result:
    {table_string}

    Provide a clear and accurate summary.
    Do not add information not present in result.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()

# EXECUTE SQL

def execute_query(query: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(query)
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    conn.close()

    return pd.DataFrame(rows, columns=columns)

# UI

st.title("🎓 Smart Multi-School SQL RAG Assistant")
st.caption("Understands natural questions and answers intelligently")

st.toggle("Show Generated SQL", key="show_sql")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if question := st.chat_input("Ask anything..."):

    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("assistant"):

        try:
            # 🔍 Detect intent
            intent = detect_intent(question)

            # 🧠 GENERAL QUESTION
            if intent == "GENERAL":
                answer = general_answer(question)
                st.markdown("### 📝 Answer")
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })
                st.stop()

            # 🗄 DATABASE QUESTION
            sql_query = generate_sql(question)

            if "NOT_POSSIBLE" in sql_query:
                st.warning("⚠️ This question cannot be answered from the database schema.")
                st.stop()

            if not is_safe_query(sql_query):
                st.error("🚫 Unsafe query detected.")
                st.stop()

            # Try executing
            try:
                df = execute_query(sql_query)
            except Exception as sql_error:

                # Retry with correction
                correction_prompt = f"""
                The following SQL caused an error:

                {sql_query}

                Error:
                {sql_error}

                Fix the query using valid tables and columns.
                Return only corrected SELECT query.
                """

                retry = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": correction_prompt}],
                    temperature=0
                )

                corrected_sql = retry.choices[0].message.content.strip()

                if not is_safe_query(corrected_sql):
                    st.error("Could not generate safe SQL.")
                    st.stop()

                df = execute_query(corrected_sql)
                sql_query = corrected_sql

            answer = format_answer(question, df)

            if st.session_state.show_sql:
                st.code(sql_query, language="sql")

            st.markdown("### 📝 Summary")
            st.markdown(answer)

            st.markdown("### 📊 Result Table")
            if not df.empty:
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No records found.")

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"❌ Error: {e}")