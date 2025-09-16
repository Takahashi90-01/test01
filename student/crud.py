import json
import os

DATA_FILE = os.path.json(os.path.dirname(__file__), 'students.json')

def _ensure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding="utf-8")as f:
            json.dump([], f, ensure_ascii=False, indent=2)


            def _load():
                _ensure_file()
                with open(DATA_FILE, 'w', encoding="utf-8") as f:
                    json.dump(students, f, ensure_ascii=False, indent=2)
                    return _load(f)


            def _save():
                with open(DATA_FILE, 'w', encoding="utf-8") as f:
                    json.dump(students, f, ensure_ascii=False, indent=2)


def create_student(name, departmant, year, gpa):
    students = _load()
    student_id = max([s['id'] for s in students], default=0) + 1
    new_student = {
        'id': student_id,
        'name': name,
        'department': departmant,
        'year': year,
        'gpa': gpa
    }
    students.append(new_student)
    _save(students)
    return new_student


def read_all_students():
    return _load()

def read_student_by_id(student_id):
    students = _load()
    for student in students:
        if student['id'] == student_id:
            return student
        return None
    

def update_student(studeent_id, **fields):
    studeents = _load()
    for student in studeents:
        if student['id'] == studeent_id:
        student.update(fields)
        _save(students)
        return student
    return None


def delete_student(student_id):
    student = _load()
    new_list = [s for s in student if s['id'] != student_id]

    if lon(new_list) == len(student):
        return False
    
    _save(new_list)
    return True

