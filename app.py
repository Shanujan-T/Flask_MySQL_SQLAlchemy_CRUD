from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from datetime import datetime

app=Flask(__name__)
app.json.sort_keys = False

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:root123@localhost/flask_web_development"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Student

class Student(db.Model):
    __tablename__="students"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    cgpa = db.Column(db.Float, nullable=False, default=0.0)
    is_active = db.Column(db.Boolean, default=True)
    joined_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route('/api/students', methods=['POST'])
def create_student():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error':'Request data is required'}),400
    
        if not data.get('full_name'):
            return jsonify ({'error':'Name is required'}),400
    
        if not data.get('age'):
            return jsonify ({'error':'Age is required'}),400
    
        if not data.get('joined_date'):
            return jsonify ({'error':'Joined Date is required'}),400

    
        new_student = Student(
            full_name=data['full_name'],
            email=data['email'],
            age=data['age'],
            cgpa=data.get('cgpa', 0.0),
            is_active=data.get('is_active', True),
            joined_date=data['joined_date']
        )
        db.session.add(new_student)
        db.session.commit()
        return jsonify({'message': 'Student added successfully!'}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
    

@app.route('/api/students', methods=['GET'])
def get_students():
    students=Student.query.all()
    students_list=[]
    for student in students:
        students_list.append({
            'id':student.id,
            'full_name':student.full_name,
            'email':student.email,
            'age':student.age,
            'cgpa':student.cgpa,
            'is_active':student.is_active,
            'joined_date':student.joined_date,
            'created_at':student.created_at
        })

    return jsonify(students_list)


@app.route('/api/students/<int:id>', methods=['GET'])
def get_student(id):
    student=Student.query.get(id)
    if not student:
        return jsonify({'message':'Student not Found'}),404
    return jsonify({
            'id':student.id,
            'full_name':student.full_name,
            'email':student.email,
            'age':student.age,
            'cgpa':student.cgpa,
            'is_active':student.is_active,
            'joined_date':student.joined_date,
            'created_at':student.created_at
    })


@app.route('/api/students/<int:id>', methods=['PUT'])
def update_student(id):
    data=request.get_json()
    student=Student.query.get(id)
    if not student:
        return jsonify({'message':'Student not Found'}),404
    try:
        student.full_name = data.get('full_name',student.full_name)
        student.email = data.get('email', student.email)
        student.age = data.get('age', student.age)
        student.cgpa = data.get('cgpa', student.cgpa)
        student.is_active = data.get('is_active', student.is_active)
        student.joined_date = data.get('joined_date', student.joined_date)
        student.created_at = data.get('created_at', student.created_at)
        db.session.commit()
        return jsonify({'message': 'Student updated successfully!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error':(e)}), 400
    

@app.route('/api/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    student=Student.query.get(id)
    if not student:
        return jsonify({'message':'Student not Found'})
    db.session.delete(student)
    db.session.commit()
    return jsonify({'message':'Student Deleted Successfully!'})


# Course

class Course(db.Model):
    __tablename__="courses"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    course_title = db.Column(db.String(100), unique=True, nullable=False)
    course_fee = db.Column(db.Float, nullable=False)
    duration_months = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text)
    is_available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


@app.route('/api/courses', methods=['POST'])
def create_course():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error':'Request data is required'}),400
    
        if not data.get('course_title'):
            return jsonify ({'error':'Course Title is required'}),400
    
        if data.get('course_fee') is None:
            return jsonify ({'error':'Course Fee is required'}),400
    
        if data.get('duration_months') is None:
            return jsonify ({'error':'Duration Months are required'}),400

    
        new_course = Course(
            course_title=data['course_title'],
            course_fee=data['course_fee'],
            duration_months=data['duration_months'],
            description=data.get('description'),
            is_available=data.get('is_available', True)
        )
        db.session.add(new_course)
        db.session.commit()
        return jsonify({'message': 'Course added successfully!'}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
    

@app.route('/api/courses', methods=['GET'])
def get_courses():
    courses=Course.query.all()
    courses_list=[]
    for course in courses:
        courses_list.append({
            'id':course.id,
            'course_title':course.course_title,
            'course_fee':course.course_fee,
            'duration_months':course.duration_months,
            'description':course.description,
            'is_available':course.is_available,
            'created_at':course.created_at
        })

    return jsonify(courses_list)


@app.route('/api/courses/<int:id>', methods=['GET'])
def get_course(id):
    course=Course.query.get(id)
    if not course:
        return jsonify({'message':'Course not Found'}),404
    return jsonify({
            'id':course.id,
            'course_title':course.course_title,
            'course_fee':course.course_fee,
            'duration_months':course.duration_months,
            'description':course.description,
            'is_available':course.is_available,
            'created_at':course.created_at
    })


@app.route('/api/courses/<int:id>', methods=['PUT'])
def update_course(id):
    data=request.get_json()
    course=Course.query.get(id)
    if not course:
        return jsonify({'message':'Course not Found'}),404
    try:
        course.course_title = data.get('course_title',course.course_title)
        course.course_fee = data.get('course_fee', course.course_fee)
        course.duration_months = data.get('duration_months', course.duration_months)
        course.description = data.get('description', course.description)
        course.is_available = data.get('is_available', course.is_available)
        course.created_at = data.get('created_at', course.created_at)
        db.session.commit()
        return jsonify({'message': 'Course updated successfully!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error':(e)}), 400
    

@app.route('/api/courses/<int:id>', methods=['DELETE'])
def delete_course(id):
    course=Course.query.get(id)
    if not course:
        return jsonify({'message':'Course not Found'})
    db.session.delete(course)
    db.session.commit()
    return jsonify({'message':'Course Deleted Successfully!'})


if __name__ == "__main__":
    try:
        with app.app_context():
            db.session.execute(text("SELECT 1"))
            print("SUCCESS: Database Connected Successfully")
            db.create_all()

    except Exception as e:
        print("ERROR: Database Connection Failed")
        print(e)

    app.run(debug=True)