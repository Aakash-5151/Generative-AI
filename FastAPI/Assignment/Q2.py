# In this q, I have created a FastAPI application that allows you to insert course data into a 
# PostgreSQL database and also store multiple courses in a JSON file. The application uses Pydantic
# models for data validation and dotenv for loading environment variables.

# Question 2
'''Design a Pydantic model for representing course information, including attributes like 
course ID (integer), course name (string), credits (integer), and instructor (string). 
Create a FastAPI POST endpoint that accepts a list of course objects conforming to this model 
and stores them in a JSON file. Implement appropriate validation to ensure data integrity.'''


from fastapi import FastAPI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import json
import os
import psycopg2
load_dotenv()

app = FastAPI()

class course(BaseModel):
    id: int
    c_name: str
    credits: int
    instructor: str
    
class Course(BaseModel):
    id: int = Field(gt=0)
    c_name: str = Field(min_length=2)
    credits: int = Field(gt=0, le=10)
    instructor: str = Field(min_length=2)
    
neon_db_url = os.getenv("NEON_URI")
print("Database URL loaded:", neon_db_url is not None)

if neon_db_url is None:
    raise ValueError("NEON_URI not found in .env file")

@app.post("/course/insert")
def insert_course(course_data: course):
    conn = psycopg2.connect(neon_db_url)
    cursor = conn.cursor()
    insert_query = "insert into course (id, c_name, credits, instructor) values (%s, %s, %s, %s)"
    cursor.execute(insert_query, (course_data.id, course_data.c_name, course_data.credits, course_data.instructor))
    
    conn.commit()
    conn.close()
    cursor.close()
    return {"message": "course data inserted successfully"}

@app.post("/courses")
def insert_courses(courses: list[Course]):

    # Convert course objects into dictionaries
    course_data = [course.model_dump() for course in courses]

    # Store data in JSON file
    with open("courses.json", "w") as file:
        json.dump(course_data, file, indent=4)

    return {
        "message": "Courses inserted successfully",
        "total_courses": len(course_data)
    }
