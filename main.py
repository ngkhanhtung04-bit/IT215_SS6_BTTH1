from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CourseCreate(BaseModel):
    code: str
    name: str = Field(min_length=1)
    duration: int = Field(gt=0)
    fee: float = Field(ge=0)

class Course(BaseModel):
    code: str
    name: str = Field(min_length=1)
    duration: int = Field(gt=0)
    fee: float = Field(ge=0)


@app.get("/courses")
def get_courses():
    return {
        "status": "ok",
        "message": "Lấy danh sách thành công!",
        "data": courses
    }


@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status": "ok",
                "message": "Lấy chi tiết khóa học thành công!",
                "data": course
            }

    raise HTTPException(status_code=404, detail="Course not found")


@app.post("/courses", status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):

    # check trùng code
    for c in courses:
        if c["code"] == course.code:
            raise HTTPException(
                status_code=400,
                detail="Code đã tồn tại"
            )

    new_id = max([c["id"] for c in courses], default=0) + 1

    new_course = {
        "id": new_id,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return {
        "status": "ok",
        "message": "Thêm khóa học thành công",
        "data": new_course
    }


@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):

    for index, c in enumerate(courses):
        if c["id"] == course_id:

            # check trùng code (trừ chính nó)
            for item in courses:
                if item["code"] == course.code and item["id"] != course_id:
                    raise HTTPException(
                        status_code=400,
                        detail="Code đã tồn tại"
                    )

            updated_course = {
                "id": course_id,
                "code": course.code,
                "name": course.name,
                "duration": course.duration,
                "fee": course.fee
            }

            courses[index] = updated_course

            return {
                "status": "ok",
                "message": "Cập nhật thành công",
                "data": updated_course
            }

    raise HTTPException(status_code=404, detail="Course not found")


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for index, c in enumerate(courses):
        if c["id"] == course_id:
            deleted = courses.pop(index)
            return {
                "status": "ok",
                "message": "Xóa thành công",
                "data": deleted
            }

    raise HTTPException(status_code=404, detail="Course not found")