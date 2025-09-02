"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime

attendance = {}

def register_student(student_id, name):
    """Register a student in the system."""
    attendance[student_id] = name
    print(f"Student registered: ID {student_id} → {name}" )
    return attendance

register_student("s1", "john")
pass

absent = {}
def mark_present(*student_ids):
    """Mark multiple students as present for today."""
    today = str(datetime.date.today())
    for i in student_ids:
            print(f"students present {today} {student_ids}")
    return attendance
    # implement logic
    
mark_present(["s1", "s2", "s3","s4"])
pass

def mark_absent(*student_ids):
    """Mark multiple students as absent for today."""
    today = str(datetime.date.today())
    for i in student_ids:
            print(f"students absent {today} {student_ids}")

mark_absent("s90", "s45", "s54","s32")

pass

def get_report(**kwargs):
    """Generate attendance report with optional filters."""
    report = {}
    # implement logic

    return report
