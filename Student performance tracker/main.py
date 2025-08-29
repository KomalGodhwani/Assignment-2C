# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import init_db, SessionLocal
from database import Student, Score  # ORM Models

app = FastAPI(title="Student Performance Tracker API")

# Create tables when app starts
init_db()

# Dependency - DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------- Student APIs -----------------

@app.post("/students/")
def add_student(name: str, department: str, db: Session = Depends(get_db)):
    student = Student(name=name, department=department)
    db.add(student)
    db.commit()
    db.refresh(student)
    return {"message": "Student added successfully", "student_id": student.id}


@app.get("/students/")
def list_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    if not students:
        return {"message": "No students available"}
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.delete("/students/{student_id}")
def remove_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": f"Student with ID {student_id} removed successfully"}


# ----------------- Scores APIs -----------------

@app.post("/students/{student_id}/scores/")
def add_score(student_id: int, subject: str, marks: float, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    score = Score(subject=subject, score=marks, student_id=student_id)
    db.add(score)
    db.commit()
    db.refresh(score)
    return {"message": f"Score for {subject} added successfully"}


@app.get("/students/{student_id}/average-score/")
def get_average_score(student_id: int, db: Session = Depends(get_db)):
    scores = db.query(Score).filter(Score.student_id == student_id).all()
    if not scores:
        return {"average_score": None}
    avg = sum([s.score for s in scores]) / len(scores)
    return {"student_id": student_id, "average_score": avg}
