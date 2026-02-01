from flask import Blueprint, request, jsonify
from .models import Student
from . import db
from flask import render_template
from sqlalchemy import or_, asc, desc

student_bp = Blueprint("students", __name__, url_prefix="/students")

# CREATE
@student_bp.route("", methods=["POST"])
def create_student():
    data = request.get_json()
    student = Student(name=data["name"], email=data["email"])
    db.session.add(student)
    db.session.commit()
    return jsonify(student.to_dict()), 201

# READ ALL

@student_bp.route("", methods=["GET"])
def get_students():
    search = request.args.get("search", "")
    sort_by = request.args.get("sort_by", "id")
    order = request.args.get("order", "asc")
    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 5))

    query = Student.query

    # 🔍 Searching
    if search:
        query = query.filter(
            or_(
                Student.name.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%")
            )
        )

    # ↕ Sorting
    sort_column = getattr(Student, sort_by, Student.id)
    if order == "desc":
        query = query.order_by(desc(sort_column))
    else:
        query = query.order_by(asc(sort_column))

    # 📄 Pagination
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        "students": [s.to_dict() for s in pagination.items],
        "total": pagination.total,
        "pages": pagination.pages,
        "current_page": pagination.page
    })

# READ ONE
@student_bp.route("/<int:id>", methods=["GET"])
def get_student(id):
    student = Student.query.get_or_404(id)
    return jsonify(student.to_dict())

# UPDATE
@student_bp.route("/<int:id>", methods=["PUT"])
def update_student(id):
    student = Student.query.get_or_404(id)
    data = request.get_json()
    student.name = data.get("name", student.name)
    student.email = data.get("email", student.email)
    db.session.commit()
    return jsonify(student.to_dict())

# DELETE
@student_bp.route("/<int:id>", methods=["DELETE"])
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({"message": "Deleted"})

@student_bp.route("/ui", methods=["GET"])
def home_ui():
    return render_template("index.html")

