
from fastapi import FastAPI
import fastapi
import psycopg2
from FastAPI.test import get_connection

app = FastAPI()

db_url = "postgresql://neondb_owner:npg_vdG9tMgXPu1m@ep-dawn-fog-beeby6s8-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"



@app.get("/stud/{student_id}")
def get_student(student_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    
    select_query = "select id from students where id = %s"
    cursor.execute(select_query, (student_id))
    
    conn.commit()
    cursor.close()
    conn.close()
    return {"msg" : "Student data inserted into the db succesfully"}