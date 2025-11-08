from fastapi import FastAPI

from src.packages.routes.router import init_routes

app = FastAPI()

init_routes(app)


@app.get("/")
def index():
    return "hello world"



# from fastapi import FastAPI

# from pydantic import BaseModel
# from typing import List, Optional, Generic, TypeVar
#
# app = FastAPI()
#
# # genric response
# T = TypeVar("T")
#
# class ApiResponseModel(BaseModel, Generic[T]):
#     message: str
#     data: Optional[T] = None
#     status: bool
#
#
# # marks model
# class StudentMarks(BaseModel):
#     student_roll: int
#     subject_id: int
#     marks_obtained: int
#
# # student model
# class StudentData(BaseModel):
#     student_roll: int
#     student_name: str
#     student_class: str
#     student_contact: int
#     student_address: str
#
# # subject model
# class SubjectData(BaseModel):
#     subject_id: int
#     subject_name: str
#     subject_status: bool
#     subject_description: str
#     min_pass_marks: int
#
#
# # database
# students: List[StudentData] = []
# subjects: List[SubjectData] = []
# student_marks: List[StudentMarks] = []
#
# # helper functions
# def check_if_roll_no_exists(roll_no: int):
#     for i, student in enumerate(students):
#         if student.student_roll == roll_no:
#             return True, i
#     return False, None
#
#
# def check_if_subject_exists(sub_id: int):
#     for i, subject in enumerate(subjects):
#         if subject.subject_id == sub_id:
#             return True, i
#     return False, None
#
# # root route
# @app.get("/")
# def index():
#     return {"message": "Student, Subject & Marks CRUD API"}
#
# # student crud
# @app.post("/students", response_model=ApiResponseModel[List[StudentData]])
# def create_student(student_data: StudentData):
#     try:
#         exists, _ = check_if_roll_no_exists(student_data.student_roll)
#         if exists:
#             return ApiResponseModel(message="Student already exists", status=False)
#         students.append(student_data)
#         return ApiResponseModel(message="Student created successfully", data=[student_data], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.get("/students", response_model=ApiResponseModel[List[StudentData]])
# def fetch_students():
#     try:
#         if not students:
#             return ApiResponseModel(message="No students found", data=[], status=False)
#         return ApiResponseModel(message="Students fetched successfully", data=students, status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.get("/students/{rid}", response_model=ApiResponseModel[List[StudentData]])
# def fetch_student_by_roll_no(rid: int):
#     try:
#         exists, i = check_if_roll_no_exists(rid)
#         if not exists:
#             return ApiResponseModel(message="Student not found", status=False)
#         return ApiResponseModel(message="Student found", data=[students[i]], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.put("/students/{rid}", response_model=ApiResponseModel[List[StudentData]])
# def update_student(rid: int, student_data: StudentData):
#     try:
#         exists, i = check_if_roll_no_exists(rid)
#         if not exists:
#             return ApiResponseModel(message="Student not found", status=False)
#         if rid != student_data.student_roll:
#             return ApiResponseModel(message="Roll number mismatch", status=False)
#         students[i] = student_data
#         return ApiResponseModel(message="Student updated successfully", data=[students[i]], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.delete("/students/{rid}", response_model=ApiResponseModel[List[StudentData]])
# def delete_student(rid: int):
#     try:
#         exists, i = check_if_roll_no_exists(rid)
#         if not exists:
#             return ApiResponseModel(message="Student not found", status=False)
#         deleted_student = students.pop(i)
#         return ApiResponseModel(message="Student deleted successfully", data=[deleted_student], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
# # subject crud
# @app.post("/subjects", response_model=ApiResponseModel[List[SubjectData]])
# def create_subject(subject_data: SubjectData):
#     try:
#         exists, _ = check_if_subject_exists(subject_data.subject_id)
#         if exists:
#             return ApiResponseModel(message="Subject already exists", status=False)
#         subjects.append(subject_data)
#         return ApiResponseModel(message="Subject created successfully", data=[subject_data], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.get("/subjects", response_model=ApiResponseModel[List[SubjectData]])
# def fetch_subjects():
#     try:
#         if not subjects:
#             return ApiResponseModel(message="No subjects found", data=[], status=False)
#         return ApiResponseModel(message="Subjects fetched successfully", data=subjects, status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.get("/subjects/{sid}", response_model=ApiResponseModel[List[SubjectData]])
# def fetch_subject_by_id(sid: int):
#     try:
#         exists, i = check_if_subject_exists(sid)
#         if not exists:
#             return ApiResponseModel(message="Subject not found", status=False)
#         return ApiResponseModel(message="Subject found", data=[subjects[i]], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.put("/subjects/{sid}", response_model=ApiResponseModel[List[SubjectData]])
# def update_subject(sid: int, subject_data: SubjectData):
#     try:
#         exists, i = check_if_subject_exists(sid)
#         if not exists:
#             return ApiResponseModel(message="Subject not found", status=False)
#         if sid != subject_data.subject_id:
#             return ApiResponseModel(message="Subject ID mismatch", status=False)
#         subjects[i] = subject_data
#         return ApiResponseModel(message="Subject updated successfully", data=[subjects[i]], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
#
# @app.delete("/subjects/{sid}", response_model=ApiResponseModel[List[SubjectData]])
# def delete_subject(sid: int):
#     try:
#         exists, i = check_if_subject_exists(sid)
#         if not exists:
#             return ApiResponseModel(message="Subject not found", status=False)
#         deleted_subject = subjects.pop(i)
#         return ApiResponseModel(message="Subject deleted successfully", data=[deleted_subject], status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
# # marks detail
# @app.post("/marks", response_model=ApiResponseModel[List[StudentMarks]])
# def add_student_marks(marks_data: StudentMarks):
#     try:
#         student_exists, _ = check_if_roll_no_exists(marks_data.student_roll)
#         subject_exists, _ = check_if_subject_exists(marks_data.subject_id)
#
#         if not student_exists:
#             return ApiResponseModel(message="Student not found", data=None, status=False)
#         if not subject_exists:
#             return ApiResponseModel(message="Subject not found", data=None, status=False)
#
#
#
#         # # check marks already mention or not
#         # for i, sm in enumerate(student_marks):
#         #     if sm.student_roll == marks_data.student_marks and sm.subject_id == marks_data.subjects:
#         #         if sm.marks == marks_data.marks:
#         #             return ApiResponseModel(message="Marks already mentioned", data=[sm], status=False)
#         #         else:
#         #             # Update marks if different
#         #             student_marks[i] = marks_data
#         #             return ApiResponseModel(message="Marks updated successfully", data=[marks_data], status=True)
#
#         student_marks.append(marks_data)
#         return ApiResponseModel(message="Marks added successfully", data=[marks_data], status=True)
#
#     except Exception as error:
#         return ApiResponseModel(message=str(error), data=None, status=False)
#
#
# @app.get("/marks", response_model=ApiResponseModel[List[StudentMarks]])
# def fetch_all_marks():
#     try:
#         if not student_marks:
#             return ApiResponseModel(message="No marks found", data=[], status=False)
#         return ApiResponseModel(message="Marks fetched successfully", data=student_marks, status=True)
#     except Exception as error:
#         return ApiResponseModel(message=str(error), status=False)
#
# # pass fail check
# @app.get("/result/{student_roll}/{subject_id}", response_model=ApiResponseModel[bool])
# def check_pass_status(student_roll: int, subject_id: int):
#     try:
#         subject_exists, subj_index = check_if_subject_exists(subject_id)
#         if not subject_exists:
#             return ApiResponseModel(message="Subject not found", data=None, status=False)
#
#         min_marks = subjects[subj_index].min_pass_marks
#
#         # Find marks entry
#         for entry in student_marks:
#             if entry.student_roll == student_roll and entry.subject_id == subject_id:
#                 passed = entry.marks_obtained >= min_marks
#                 msg = "Student Passed" if passed else "Student Failed"
#                 return ApiResponseModel(message=msg, data=passed, status=True)
#
#         return ApiResponseModel(message="Marks not found for given student and subject", data=None, status=False)
#
#     except Exception as error:
#         return ApiResponseModel(message=str(error), data=None, status=False)
