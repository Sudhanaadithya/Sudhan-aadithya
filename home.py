from flask import Flask, render_template, request, redirect, url_for, flash, session
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = "my_secret_key"

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")  # Make sure MongoDB is running
db = client["skillhire_db"]

students = db["students"]                # Stores login credentials
student_profiles = db["student_profiles"]  # Stores student profile details

# Home Page
@app.route('/')
def home():
    return render_template('home.html')

# Student Login
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        college_email = request.form.get('college_email').strip()
        password = request.form.get('password').strip()

        # Debug print to verify what is entered
        print("Login attempt:", college_email, password)

        # Check if student exists in DB
        student = students.find_one({
            'email': college_email,    # ✅ Make sure key name matches registration
            'password': password
        })

        if student:
            session['student_email'] = college_email
            flash("Login Successful!", "success")
            print("✅ Redirecting to dashboard")
            return redirect(url_for('student_dashboard'))
        else:
            flash("Invalid credentials. Try again.", "error")
            print("❌ Invalid login")
            return redirect(url_for('student_login'))

    return render_template('student_login.html')


# Student Registration
@app.route('/student_register', methods=['GET', 'POST'])
def student_register():
    if request.method == 'POST':
        fullname = request.form.get('fullname')
        dob = request.form.get('dob')
        student_id = request.form.get('student_id')
        college_name = request.form.get('college_name')
        program = request.form.get('program')
        mobile = request.form.get('mobile')
        college_email = request.form.get('college_email')
        personal_email = request.form.get('personal_email')
        password = request.form.get('password')

        if student_profiles.find_one({'college_email': college_email}):
            flash("Email already registered!", "error")
            return redirect(url_for('student_register'))

        students.insert_one({
            'email': college_email,
            'password': password
        })

        student_profiles.insert_one({
            'fullname': fullname,
            'dob': dob,
            'student_id': student_id,
            'college_name': college_name,
            'program': program,
            'mobile': mobile,
            'college_email': college_email,
            'personal_email': personal_email
        })

        flash("✅ Registration successful! Please login.", "success")
        return redirect(url_for('student_login'))

    return render_template('student_register.html')


# Student Dashboard
@app.route('/student_dashboard')
def student_dashboard():
    return "<h1 style='text-align:center;margin-top:100px;'>🎓 Welcome to Student Dashboard</h1>"

@app.route('/logout')
def logout():
    session.pop('student_email', None)
    flash("Logged out successfully!", "info")
    return redirect(url_for('home'))

# Recruiter Page
@app.route('/recruiter')
def recruiter():
    return "<h1 style='text-align:center;margin-top:100px;'>🏢 Recruiter Dashboard Coming Soon</h1>"

# College Page
@app.route('/college')
def college():
    return "<h1 style='text-align:center;margin-top:100px;'>🏫 College Dashboard Coming Soon</h1>"

if __name__ == '__main__':
    app.run(debug=True)
