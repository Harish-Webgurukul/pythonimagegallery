from flask import Flask,render_template, request,redirect,session
import mysql.connector
# database connection
cnx = mysql.connector.connect(user='root', password='root',
                                 host='127.0.0.1',
                                 database='imagegallery2')
cursor= cnx.cursor()

# class object
app = Flask(__name__)
# secret key to use session
app.secret_key = "mysecret"

# home page
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/check_login", methods=['POST'])
def check_login():
    email = request.form['email']
    password = request.form['password']
    query = "SELECT * FROM users WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))
    res = cursor.fetchall()
    return str(res)

@app.route("/logout")
def logout():
    return redirect("/login")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/getdata", methods=['POST'])
def getdata():
    fname = request.form['fname']
    lname = request.form['lname']
    email = request.form['email']
    password = request.form['password']
    query = "INSERT INTO users(fname, lname, email, password, role_id, created_at, updated_at) VALUES(%s, %s, %s, %s,%s,NOW(),NOW())"
    cursor.execute(query, (fname, lname, email, password, 2))
    cnx.commit()
    return str("User Registered!")

# admin routes--------------------------
@app.route("/dashboard")
def dashboard():
    return render_template('admin/dashboard.html')

app.run(debug=True)