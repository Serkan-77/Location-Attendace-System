from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from . import models, schemas
from .utils import calculate_distance_m

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Backend is running"}


@app.post("/courses")
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    new_course = models.Course(
        course_name=course.course_name,
        target_lat=course.target_lat,
        target_lon=course.target_lon,
        allowed_radius_m=course.allowed_radius_m
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return {
        "message": "Course created successfully",
        "course": {
            "id": new_course.id,
            "course_name": new_course.course_name,
            "target_lat": new_course.target_lat,
            "target_lon": new_course.target_lon,
            "allowed_radius_m": new_course.allowed_radius_m
        }
    }
    
@app.get("/courses")
def get_courses(db: Session = Depends(get_db)):
    courses = db.query(models.Course).all()
    
    return [
        {
            "id": course.id,
            "course_name": course.course_name,
            "target_lat": course.target_lat,
            "target_long": course.target_lon,
            "allowed_radius": course.allowed_radius_m
        }
        for course in courses
    ]
    
@app.post("/students")
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Student(
        student_no = student.student_no,
        name = student.name
    )
    
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    
    return {
        "message": "Student created successfully",
        "student": {
            "id": new_student.id,
            "student_no": new_student.student_no,
            "name": new_student.name
        }
    }
    
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    
    return [
        {
            "id": s.id,
            "student_no": s.student_no,
            "name": s.name
        }
        for s in students
    ]
    
@app.post("/session/start/{course.id}")
def start_session(course_id: int, db: Session = Depends(get_db)):
    db.query(models.AttendanceSession).filter(
        models.AttendanceSession.course_id == course_id,
        models.AttendanceSession.is_active == 1
    ).update({"is_active": 0})
    
    new_session = models.AttendanceSession(
        course_id = course_id,
        is_active = 1
    )
    
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    
    return {
        "message": "Session started",
        "session_id": new_session.id,
        "course_id": new_session.course_id
    }
    
@app.post("/session/stop/{course.id}")
def stop_session(course_id: int, db: Session = Depends(get_db)):
    db.query(models.AttendanceSession).filter(
        models.AttendanceSession.course_id == course_id,
        models.AttendanceSession.is_active == 1
    ).update({"is_active": 0})
    
    db.commit()
    
    return {"message": "Session stopped"}

@app.post("/attendance/sign")
def sign_attendance(data: schemas.AttendanceSignRequest, db: Session = Depends(get_db)):
    session = db.query(models.AttendanceSession).filter(
        models.AttendanceSession.course_id == data.course_id,
        models.AttendanceSession.is_active == 1
    ).first()
    
    if not session:
        return {"message": "No active attendance session for this course"}
    
    existing_attendance = db.query(models.Attendance).filter(
        models.Attendance.student_id == data.student_id,
        models.Attendance.session_id == session.id
    ).first()
    
    if existing_attendance:
        return {"message": "You already signed this attendance session"}
    
    course = db.query(models.Course).filter(
        models.Course.id == data.course_id
    ).first()
    
    if not course:
        return {"message": "Course not found"}
    
    distance_m = calculate_distance_m(
        course.target_lat,
        course.target_lon,
        data.lat,
        data.lon
    )
    
    status = "rejected"
    reason = "Too far from course location"
    
    if data.accuracy > 20:
        reason = "Location accuracy is too low"
    elif distance_m <= course.allowed_radius_m:
        status = "present"
        reason = "Attendance accepted"
        
    new_attendance = models.Attendance(
        student_id=data.student_id,
        course_id=data.course_id,
        session_id=session.id,
        student_lat=data.lat,
        student_lon=data.lon,
        accuracy=data.accuracy,
        distance_m=distance_m,
        status=status,
        reason=reason
    )
    
    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)
    
    return {
        "message": reason,
        "status": status,
        "distance_m": new_attendance.distance_m,
        "attendance_id": new_attendance.id
    }
    
@app.get("/sessions/active")
def get_active_sessions(db: Session = Depends(get_db)):
    sessions = db.query(models.AttendanceSession).filter(
        models.AttendanceSession.is_active == 1
    ).all()

    result = []

    for s in sessions:
        course = db.query(models.Course).filter(
            models.Course.id == s.course_id
        ).first()

        result.append({
            "session_id": s.id,
            "course_id": s.course_id,
            "course_name": course.course_name if course else "Unknown"
        })

    return result