# this code solves the assignment question 1 and 3 of the fastapi assignment

from fastapi import FastAPI
import psycopg2
from psycopg2.extras import RealDictCursor
# from test import get_connection
from fastapi import HTTPException

app = FastAPI()

db_url = "postgresql://neondb_owner:npg_vdG9tMgXPu1m@ep-dawn-fog-beeby6s8-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
print("URL loaded:", db_url is not None)

def get_connection():
    conn = psycopg2.connect(db_url, cursor_factory=RealDictCursor)
    return conn

# @app.get("/stud/{student_id}")
# def get_student(student_id: int):
#     conn = get_connection()
#     cursor = conn.cursor()
#     select_query = "select id from students where id = %s"
#     cursor.execute(select_query, (student_id,))    
#     conn.commit()
#     cursor.close()
#     conn.close()
#     return {"msg" : "Student data inserted into the db succesfully"}

@app.get("/stud/{student_id}")
def get_student(student_id: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        select_query = "SELECT * FROM student WHERE id = %s"
        cursor.execute(select_query, (student_id,))
        student = cursor.fetchone()
        cursor.close()
        conn.close()
    except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    if student is None:
        raise HTTPException(status_code =404, detail="Student data is not found")

    return student

@app.delete("/stud/{student_id}")
def delete_stud(student_id: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        delete_query = "delete from student where id = %s"
        cursor.execute(delete_query, (student_id,))
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        raise HTTPException(status_code= 500, detail = str(e) + "Error while deleting the student data")
    
    if student_id is None:
        raise HTTPException(status_code = 404, detail = "Student data not found")