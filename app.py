from flask import Flask, render_template, request, redirect, url_for, flash, session
import MySQLdb
import bcrypt
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'passwd': '',  # Default XAMPP MySQL password is empty
    'db': 'registration_app'
}

def get_db_connection():
    """Create and return database connection"""
    try:
        connection = MySQLdb.connect(**DB_CONFIG)
        return connection
    except MySQLdb.Error as e:
        print(f"Database connection error: {e}")
        return None

def hash_password(password):
    """Hash password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

def check_password(password, hashed):
    """Check if password matches the hashed password"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

@app.route('/')
def home():
    """Home page - redirect to login if not logged in"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if request.method == 'POST':
        # Get form data
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        phone = request.form['phone']
        address = request.form['address']
        city = request.form['city']
        country = request.form['country']
        
        # Basic validation
        if not all([username, email, password, confirm_password, first_name, last_name, phone, address]):
            flash('All fields are required!', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'error')
            return render_template('register.html')
        
        # Check if username or email already exists
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT id FROM users WHERE username = %s OR email = %s", (username, email))
            existing_user = cursor.fetchone()
            
            if existing_user:
                flash('Username or email already exists!', 'error')
                cursor.close()
                connection.close()
                return render_template('register.html')
            
            # Hash password and insert user
            hashed_password = hash_password(password)
            
            try:
                cursor.execute("""
                    INSERT INTO users (username, email, password, first_name, last_name, phone, address, city, country)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (username, email, hashed_password, first_name, last_name, phone, address, city, country))
                
                connection.commit()
                flash('Registration successful! Please login.', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('login'))
                
            except MySQLdb.Error as e:
                flash(f'Registration failed: {e}', 'error')
                cursor.close()
                connection.close()
        else:
            flash('Database connection failed!', 'error')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if not username or not password:
            flash('Username and password are required!', 'error')
            return render_template('login.html')
        
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT id, username, password FROM users WHERE username = %s", (username,))
            user = cursor.fetchone()
            
            if user and check_password(password, user[2]):
                session['user_id'] = user[0]
                session['username'] = user[1]
                flash('Login successful!', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password!', 'error')
            
            cursor.close()
            connection.close()
        else:
            flash('Database connection failed!', 'error')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    """User dashboard - only accessible after login"""
    if 'user_id' not in session:
        flash('Please login to access dashboard!', 'error')
        return redirect(url_for('login'))
    
    # Get user details
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT username, email, first_name, last_name, phone, address, city, country, created_at
            FROM users WHERE id = %s
        """, (session['user_id'],))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if user:
            user_data = {
                'username': user[0],
                'email': user[1],
                'first_name': user[2],
                'last_name': user[3],
                'phone': user[4],
                'address': user[5],
                'city': user[6],
                'country': user[7],
                'created_at': user[8]
            }
            return render_template('dashboard.html', user=user_data)
    
    flash('Error loading user data!', 'error')
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    """Logout user and clear session"""
    session.clear()
    flash('You have been logged out!', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
