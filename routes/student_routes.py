from flask import Blueprint, jsonify, request, render_template

from database.database import db
from models.student import Student

student_bp = Blueprint("student_bp", __name__)


# ==========================================
# CREAR ESTUDIANTE
# ==========================================

@student_bp.route("/students", methods=["POST"])
def create_student():

    data = request.json

    # VALIDACIONES
    required_fields = [
        "dni",
        "name",
        "age",
        "grade",
        "is_approved"
    ]

    for field in required_fields:

        if field not in data:

            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    # VALIDAR DNI ÚNICO
    existing_student = Student.query.filter_by(
        dni=data["dni"]
    ).first()

    if existing_student:

        return jsonify({
            "error": "DNI already exists"
        }), 400

    # CREAR ESTUDIANTE
    new_student = Student(
        dni=data["dni"],
        name=data["name"],
        age=data["age"],
        grade=data["grade"],
        is_approved=data["is_approved"]
    )

    db.session.add(new_student)
    db.session.commit()

    return jsonify({
        "message": "Student created successfully"
    }), 201


# ==========================================
# OBTENER TODOS
# ==========================================

@student_bp.route("/students", methods=["GET"])
def get_students():

    students = Student.query.all()

    result = []

    for student in students:

        result.append(student.to_dict())

    return jsonify(result), 200


# ==========================================
# OBTENER POR ID
# ==========================================

@student_bp.route("/students/<int:id>", methods=["GET"])
def get_student(id):

    student = Student.query.get(id)

    if not student:

        return jsonify({
            "error": "Student not found"
        }), 404

    return jsonify(student.to_dict()), 200

# ==========================================
# ACTUALIZAR ESTUDIANTE
# ==========================================

@student_bp.route("/students/<int:id>", methods=["PUT"])
def update_student(id):

    student = Student.query.get(id)

    if not student:

        return jsonify({
            "error": "Student not found"
        }), 404

    data = request.json

    # ACTUALIZAR CAMPOS
    student.dni = data.get("dni", student.dni)
    student.name = data.get("name", student.name)
    student.age = data.get("age", student.age)
    student.grade = data.get("grade", student.grade)
    student.is_approved = data.get(
        "is_approved",
        student.is_approved
    )

    db.session.commit()

    return jsonify({
        "message": "Student updated successfully"
    }), 200

# ==========================================
# ELIMINAR ESTUDIANTE
# ==========================================

@student_bp.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    student = Student.query.get(id)

    if not student:

        return jsonify({
            "error": "Student not found"
        }), 404

    db.session.delete(student)
    db.session.commit()

    return jsonify({
        "message": "Student deleted successfully"
            }), 200


# ==========================================
# CREACIÓN MASIVA
# ==========================================

@student_bp.route("/students/bulk", methods=["POST"])
def bulk_insert_students():

    data = request.json

    students = []

    for item in data:

        # VALIDAR DNI DUPLICADO
        existing_student = Student.query.filter_by(
            dni=item["dni"]
        ).first()

        if existing_student:

            return jsonify({
                "error": f'DNI already exists: {item["dni"]}'
            }), 400

        student = Student(
            dni=item["dni"],
            name=item["name"],
            age=item["age"],
            grade=item["grade"],
            is_approved=item["is_approved"]
        )

        students.append(student)

    db.session.add_all(students)
    db.session.commit()

    return jsonify({
        "message": "Students inserted successfully"
    }), 201

# ==========================================
# PROMEDIO DE NOTAS
# ==========================================

@student_bp.route("/students/average", methods=["GET"])
def average_grade():

    students = Student.query.all()

    if len(students) == 0:

        return jsonify({
            "average_grade": 0
        }), 200

    total = 0

    for student in students:

        total += student.grade

    average = total / len(students)

    return jsonify({
        "average_grade": round(average, 2)
    }), 200

# ==========================================
# TABLA HTML
# ==========================================

@student_bp.route("/students/table", methods=["GET"])
def students_table():

    students = Student.query.all()

    return render_template(
        "partials/tabla.html",
        students=students
    )