from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from .database import Base

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key = True, index = True)
    course_name = Column(String, nullable = False)
    target_lat = Column(Float, nullable = False)
    target_lon = Column(Float, nullable = False)
    allowed_radius_m = Column(Float, nullable = False, default = 8.0)
    
class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key = True, index = True)
    student_no = Column(String, nullable = False, unique = True)
    name = Column(String, nullable = False) 
    
class AttendanceSession(Base):
    __tablename__ = "attendance_sessions"
    
    id = Column(Integer, primary_key = True, index = True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable = False)
    is_active = Column(Integer, nullable = False, default = 1)
    started_at = Column(DateTime, nullable = False, default = datetime.utcnow)    
    
class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    session_id = Column(Integer, ForeignKey("attendance_sessions.id"), nullable=False)

    timestamp = Column(DateTime, nullable=False, default=datetime.utcnow)

    student_lat = Column(Float, nullable=False)
    student_lon = Column(Float, nullable=False)
    accuracy = Column(Float, nullable=False)
    distance_m = Column(Float, nullable=False)

    status = Column(String, nullable=False)
    reason = Column(String, nullable=False)
    
    