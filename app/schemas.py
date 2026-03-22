from pydantic import BaseModel

class CourseCreate(BaseModel):
    course_name : str
    target_lat : float
    target_lon : float
    allowed_radius_m: float = 8.0
    
class StudentCreate(BaseModel):
    student_no: str
    name: str
    
class AttendanceSignRequest(BaseModel):
    student_id: int
    course_id: int
    lat: float
    lon: float
    accuracy: float