from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Student_Score_API"
)



# Student result dataset
students = [
    
    {"roll_no": 1, "name": "Aarav", "maths": 85, "science": 90, "english": 78, "marathi": 88, "social_science": 82},
    {"roll_no": 2, "name": "Aditi", "maths": 92, "science": 88, "english": 85, "marathi": 90, "social_science": 87},
    {"roll_no": 3, "name": "Rahul", "maths": 65, "science": 70, "english": 72, "marathi": 75, "social_science": 68},
    {"roll_no": 4, "name": "Sneha", "maths": 95, "science": 93, "english": 91, "marathi": 89, "social_science": 94},
    {"roll_no": 5, "name": "Rohan", "maths": 76, "science": 80, "english": 74, "marathi": 82, "social_science": 79},
    {"roll_no": 6, "name": "Priya", "maths": 88, "science": 85, "english": 90, "marathi": 92, "social_science": 86},
    {"roll_no": 7, "name": "Amit", "maths": 55, "science": 62, "english": 60, "marathi": 65, "social_science": 58},
    {"roll_no": 8, "name": "Pooja", "maths": 82, "science": 86, "english": 88, "marathi": 84, "social_science": 80},
    {"roll_no": 9, "name": "Karan", "maths": 72, "science": 75, "english": 70, "marathi": 78, "social_science": 74},
    {"roll_no": 10, "name": "Neha", "maths": 90, "science": 92, "english": 87, "marathi": 91, "social_science": 89},
    {"roll_no": 11, "name": "Sahil", "maths": 68, "science": 72, "english": 75, "marathi": 70, "social_science": 73},
    {"roll_no": 12, "name": "Riya", "maths": 94, "science": 89, "english": 93, "marathi": 95, "social_science": 90},
    {"roll_no": 13, "name": "Om", "maths": 60, "science": 65, "english": 68, "marathi": 72, "social_science": 63},
    {"roll_no": 14, "name": "Kavya", "maths": 84, "science": 87, "english": 82, "marathi": 90, "social_science": 85},
    {"roll_no": 15, "name": "Vivek", "maths": 78, "science": 74, "english": 80, "marathi": 76, "social_science": 81},
    {"roll_no": 16, "name": "Anjali", "maths": 91, "science": 94, "english": 89, "marathi": 93, "social_science": 92},
    {"roll_no": 17, "name": "Nikhil", "maths": 48, "science": 55, "english": 60, "marathi": 58, "social_science": 52},
    {"roll_no": 18, "name": "Isha", "maths": 86, "science": 82, "english": 88, "marathi": 85, "social_science": 90},
    {"roll_no": 19, "name": "Aditya", "maths": 73, "science": 78, "english": 75, "marathi": 80, "social_science": 76},
    {"roll_no": 20, "name": "Meera", "maths": 89, "science": 91, "english": 94, "marathi": 92, "social_science": 88}
]

@app.get("/")
def home():
    return {"message": "SSC Student Result API"}

@app.get("/students")
def get_students():
    return {
        "total_students": len(students),
        "data": students
    }

@app.get("/students/{roll_no}")
def get_student(roll_no: int):

    for student in students:
        if student["roll_no"] == roll_no:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )