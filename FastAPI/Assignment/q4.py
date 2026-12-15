from fastapi import FastAPI
import psycopg2
from psycopg2.extras import RealDictCursor
# from test import get_connection
from fastapi import HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

db_url = "postgresql://neondb_owner:npg_vdG9tMgXPu1m@ep-dawn-fog-beeby6s8-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
print("URL loaded:", db_url is not None)

def get_connection():
    conn = psycopg2.connect(db_url, cursor_factory=RealDictCursor)
    return conn

class Student(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=2)
    age: int = Field(gt=0, le=120)
    
@app.put("/stud/{student_id}")
def update_student(student_id: int, student: Student):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        update_query = "update student set name = %s, age = %s where id = %s"
        cursor.execute(update_query, (student.name, student.age, student_id))
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        raise HTTPException(status_code = 500, detail = str(e) + "Error while updating the student data")
    return {"message": "Student data updated successfully", "student_id": student_id, "updated_data": student.dict()}

# partial update endpoint for student data
@app.patch("/stud/{student_id}")
def partial_update_student(student_id: int, student: Student):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        update_query = "update student set name = COALESCE(%s, name), age = COALESCE(%s, age) where id = %s"
        cursor.execute(update_query, (student.name, student.age, student_id))
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e) + "Error while partially updating the student data")
    return {"message": "Student data partially updated successfully", "student_id": student_id, "updated_data": student.dict(exclude_unset=True)}


    
