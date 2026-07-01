from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: float

@app.post("/courses")
def create_course(course: Course):
    if course.name == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    if course.duration <= 0:
        raise HTTPException(status_code=400, detail="Duration must be greater than 0")
    if course.fee < 0:
        raise HTTPException(status_code=400, detail="Fee must be greater than or equal to 0")

    for item in courses:
        if item["code"] == course.code:
            raise HTTPException(status_code=400, detail="Code already exists")

    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)
    return {
        "message": "Create course successfully",
        "data": new_course
    }

@app.get("/courses")
def get_courses(keyword: str = None, min_fee: float = None, max_fee: float = None):
    result = []

    for item in courses:
        if keyword:
            if keyword.lower() not in item["name"].lower() and keyword.lower() not in item["code"].lower():
                continue

        if min_fee is not None:
            if item["fee"] < min_fee:
                continue

        if max_fee is not None:
            if item["fee"] > max_fee:
                continue

        result.append(item)

    return result

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for item in courses:
        if item["id"] == course_id:
            return item
    raise HTTPException(status_code=404, detail="Course not found")

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    if course.name == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    if course.duration <= 0:
        raise HTTPException(status_code=400, detail="Duration must be greater than 0")
    if course.fee < 0:
        raise HTTPException(status_code=400, detail="Fee must be greater than or equal to 0")

    for item in courses:
        if item["code"] == course.code and item["id"] != course_id:
            raise HTTPException(status_code=400, detail="Code already exists")

    for item in courses:
        if item["id"] == course_id:
            item["code"] = course.code
            item["name"] = course.name
            item["duration"] = course.duration
            item["fee"] = course.fee
            return {
                "message": "Update course successfully",
                "data": item
            }

    raise HTTPException(status_code=404, detail="Course not found")

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for item in courses:
        if item["id"] == course_id:
            courses.remove(item)
            return {"message": "Delete course successfully"}

    raise HTTPException(status_code=404, detail="Course not found")