
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash
)

from routes.auth import login_required

from models.student import (
    get_all_students,
    get_student_by_id,
    add_student,
    update_student,
    delete_student
)

student_bp = Blueprint("students", __name__)


@student_bp.route("/students")
@login_required
def list_students():

    search = request.args.get("search", "").strip()

    students = get_all_students(search)

    return render_template(
        "students.html",
        students=students,
        search=search
    )


@student_bp.route("/students/add", methods=["GET", "POST"])
@login_required
def add_student_route():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        department = request.form.get("department", "").strip()
        year = request.form.get("year", "").strip()

        if not all([name, email, department, year]):
            flash("Please fill all fields.", "danger")
            return redirect(url_for("students.add_student_route"))

        try:
            study_year = int(year)

            if study_year not in [1, 2, 3, 4]:
                raise ValueError

        except ValueError:
            flash("Year must be between 1 and 4.", "danger")
            return redirect(url_for("students.add_student_route"))

        add_student(name, email, department, study_year)

        flash("Student added successfully!", "success")

        return redirect(url_for("students.list_students"))

    return render_template("add_student.html")


@student_bp.route("/students/edit/<int:student_id>", methods=["GET", "POST"])
@login_required
def edit_student_route(student_id):

    student = get_student_by_id(student_id)

    if not student:
        flash("Student not found.", "danger")
        return redirect(url_for("students.list_students"))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        department = request.form.get("department", "").strip()
        year = request.form.get("year", "").strip()

        if not all([name, email, department, year]):
            flash("All fields are required.", "danger")
            return redirect(
                url_for("students.edit_student_route", student_id=student_id)
            )

        try:
            study_year = int(year)

            if study_year not in [1, 2, 3, 4]:
                raise ValueError

        except ValueError:
            flash("Year must be between 1 and 4.", "danger")
            return redirect(
                url_for("students.edit_student_route", student_id=student_id)
            )

        update_student(
            student_id, name, email, department, study_year
        )

        flash("Student updated successfully!", "success")

        return redirect(url_for("students.list_students"))

    return render_template("edit_student.html", student=student)


@student_bp.route("/students/delete/<int:student_id>", methods=["POST"])
@login_required
def delete_student_route(student_id):

    student = get_student_by_id(student_id)

    if not student:
        flash("Student not found.", "danger")
    else:
        delete_student(student_id)
        flash("Student deleted successfully!", "success")

    return redirect(url_for("students.list_students"))
