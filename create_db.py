import sqlite3
import os

# Delete old DB if exists
if os.path.exists("school.db"):
    os.remove("school.db")

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# CREATE TABLES

cursor.execute("""
CREATE TABLE schools (
    school_id INTEGER PRIMARY KEY,
    school_name TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL,
    school_id INTEGER,
    FOREIGN KEY (school_id) REFERENCES schools(school_id)
)
""")

cursor.execute("""
CREATE TABLE teachers (
    teacher_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    dept_id INTEGER,
    school_id INTEGER,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id),
    FOREIGN KEY (school_id) REFERENCES schools(school_id)
)
""")

cursor.execute("""
CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    dept_id INTEGER,
    year INTEGER,
    school_id INTEGER,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id),
    FOREIGN KEY (school_id) REFERENCES schools(school_id)
)
""")

cursor.execute("""
CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT,
    dept_id INTEGER,
    teacher_id INTEGER,
    school_id INTEGER,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id),
    FOREIGN KEY (teacher_id) REFERENCES teachers(teacher_id),
    FOREIGN KEY (school_id) REFERENCES schools(school_id)
)
""")

cursor.execute("""
CREATE TABLE enrollments (
    enrollment_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")

cursor.execute("""
CREATE TABLE attendance (
    attendance_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id INTEGER,
    percentage REAL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")

cursor.execute("""
CREATE TABLE exams (
    exam_id INTEGER PRIMARY KEY,
    course_id INTEGER,
    exam_date TEXT,
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")

cursor.execute("""
CREATE TABLE results (
    result_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    exam_id INTEGER,
    marks INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (exam_id) REFERENCES exams(exam_id)
)
""")

# INSERT SCHOOLS

schools = [
    (1, "SIT Tumkur"),
    (2, "RV College")
]
cursor.executemany("INSERT INTO schools VALUES (?,?)", schools)

# INSERT DEPARTMENTS

departments = [
    # SIT
    (1, "Computer Science", 1),
    (2, "Electronics", 1),
    (3, "Mechanical", 1),

    # RV
    (4, "Computer Science", 2),
    (5, "Mechanical", 2),
    (6, "Civil", 2),
]
cursor.executemany("INSERT INTO departments VALUES (?,?,?)", departments)

# INSERT TEACHERS

teachers = [
    (1, "Dr. Rao", "rao@sit.edu", 1, 1),
    (2, "Prof. Mehta", "mehta@sit.edu", 2, 1),
    (3, "Dr. Sharma", "sharma@sit.edu", 3, 1),

    (4, "Dr. Kumar", "kumar@rv.edu", 4, 2),
    (5, "Prof. Nair", "nair@rv.edu", 5, 2),
]
cursor.executemany("INSERT INTO teachers VALUES (?,?,?,?,?)", teachers)

# INSERT STUDENTS

students = [
    # SIT Students
    (1, "Darshan", "darshan@sit.edu", 1, 3, 1),
    (2, "Ananya", "ananya@sit.edu", 1, 2, 1),
    (3, "Rohit", "rohit@sit.edu", 2, 4, 1),
    (4, "Priya", "priya@sit.edu", 3, 1, 1),
    (5, "Karthik", "karthik@sit.edu", 1, 4, 1),

    # RV Students
    (6, "Rahul", "rahul@rv.edu", 4, 3, 2),
    (7, "Sneha", "sneha@rv.edu", 5, 4, 2),
    (8, "Arjun", "arjun@rv.edu", 4, 2, 2),
    (9, "Megha", "megha@rv.edu", 6, 1, 2),
    (10, "Vikram", "vikram@rv.edu", 5, 4, 2),
]
cursor.executemany("INSERT INTO students VALUES (?,?,?,?,?,?)", students)

# INSERT COURSES

courses = [
    # SIT
    (1, "Database Systems", 1, 1, 1),
    (2, "Digital Electronics", 2, 2, 1),
    (3, "Thermodynamics", 3, 3, 1),

    # RV
    (4, "AI Fundamentals", 4, 4, 2),
    (5, "Machine Design", 5, 5, 2),
]
cursor.executemany("INSERT INTO courses VALUES (?,?,?,?,?)", courses)

# INSERT ENROLLMENTS

enrollments = [
    (1, 1, 1), (2, 2, 1), (3, 3, 2),
    (4, 6, 4), (5, 7, 5), (6, 8, 4),
]
cursor.executemany("INSERT INTO enrollments VALUES (?,?,?)", enrollments)

# INSERT ATTENDANCE

attendance = [
    (1, 1, 1, 92.5),
    (2, 2, 1, 88.0),
    (3, 6, 4, 90.0),
    (4, 7, 5, 84.5),
]
cursor.executemany("INSERT INTO attendance VALUES (?,?,?,?)", attendance)

# INSERT EXAMS

exams = [
    (1, 1, "2026-02-10"),
    (2, 4, "2026-03-15"),
]
cursor.executemany("INSERT INTO exams VALUES (?,?,?)", exams)

# INSERT RESULTS

results = [
    (1, 1, 1, 89),
    (2, 2, 1, 91),
    (3, 6, 2, 85),
    (4, 7, 2, 78),
]
cursor.executemany("INSERT INTO results VALUES (?,?,?,?)", results)

conn.commit()
conn.close()

print("✅ Multi-school database created successfully!")