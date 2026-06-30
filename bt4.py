from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()

list_student = []
class Student(BaseModel):
    full_name : int = Field(..., min, min_length=3)
    email : str = Field(description="Nhập địa chỉ email người dùng")
    age : int = Field(gt=0)
    courses : str = Field(description="Nhập khoá học đăng kí")
    phone : str = Field(description="Nhập số điện thoại của người dùng")

@app.post("/students")
def create_student(new_student : Student):
    list_student.append(new_student)
    return {
        "message" : "Đã thêm sinh viên vào danh sách",
        "new_student": new_student,
        "data": list_student
    }

