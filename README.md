# Flask User Registration & Login System

A secure and professional user registration and login system built with Flask and MySQL/MariaDB. This application provides complete user authentication with password hashing, session management, and a clean, responsive interface.

## 🚀 Features

- **User Registration**: Comprehensive registration form with 8+ fields
- **Secure Authentication**: Password hashing using Werkzeug security
- **Session Management**: Secure user sessions with automatic logout
- **Responsive Design**: Clean, modern UI that works on all devices
- **Database Integration**: MySQL/MariaDB database with XAMPP support
- **Input Validation**: Server-side validation for all user inputs
- **Security Features**: Protection against SQL injection and password security

## 📋 User Fields

The registration system captures the following user information:

- Username (unique)
- Email (unique)
- Password (hashed)
- Full Name
- Phone Number
- Date of Birth
- Gender
- Address

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Database**: MySQL/MariaDB (via XAMPP)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Security**: Werkzeug password hashing
- **Environment**: Python virtual environment

## 📦 Installation & Setup

### Prerequisites

- Python 3.7 or higher
- XAMPP (for MySQL/MariaDB)
- Git (for cloning the repository)

### Step 1: Clone the Repository

\`\`\`bash
git clone https://github.com/yourusername/flask-registration-app.git
cd flask-registration-app
\`\`\`

### Step 2: Set Up XAMPP

1. Download and install [XAMPP](https://www.apachefriends.org/)
2. Start Apache and MySQL services from XAMPP Control Panel
3. Open phpMyAdmin at `http://localhost/phpmyadmin`

### Step 3: Create Database

1. In phpMyAdmin, click on "SQL" tab
2. Copy and paste the content from `scripts/create_database.sql`
3. Click "Go" to execute the SQL commands

### Step 4: Set Up Python Environment

\`\`\`bash

# Create virtual environment

python -m venv venv

# Activate virtual environment

# On Windows:

venv\Scripts\activate

# On macOS/Linux:

source venv/bin/activate

# Install dependencies

pip install -r requirements.txt
\`\`\`

### Step 5: Configure Environment

1. Copy `.env.example` to `.env` (if needed)
2. Update database credentials in `.env` if different from defaults

### Step 6: Run the Application

\`\`\`bash
python app.py
\`\`\`

Visit `http://localhost:5000` in your browser.

## 🎯 Usage

### Registration

1. Navigate to the registration page
2. Fill in all required fields (minimum 8 fields)
3. Submit the form to create your account
4. You'll be redirected to the login page

### Login

1. Enter your username and password
2. Click "Login" to access your dashboard
3. View your profile information on the dashboard

### Logout

- Click the "Logout" button to end your session securely

## 📁 Project Structure

\`\`\`
flask-registration-app/
│
├── app.py # Main Flask application
├── requirements.txt # Python dependencies
├── .env # Environment variables
├── .gitignore # Git ignore rules
├── README.md # Project documentation
├── LICENSE # MIT License
│
├── templates/ # HTML templates
│ ├── base.html # Base template
│ ├── register.html # Registration form
│ ├── login.html # Login form
│ └── dashboard.html # User dashboard
│
├── scripts/ # Database scripts
│ └── create_database.sql
│
└── static/ # Static files (CSS, JS, images)
└── style.css # Custom styles
\`\`\`

## 🔒 Security Features

- **Password Hashing**: All passwords are hashed using Werkzeug's security functions
- **Session Management**: Secure session handling with automatic cleanup
- **Input Validation**: Server-side validation prevents malicious input
- **SQL Injection Protection**: Parameterized queries protect against SQL injection
- **Unique Constraints**: Username and email uniqueness enforced at database level

## 🐛 Troubleshooting

### Common Issues

**Database Connection Error**

- Ensure XAMPP MySQL service is running
- Check database credentials in `.env` file
- Verify database exists by running the SQL script

**Module Not Found Error**

- Activate your virtual environment
- Install dependencies: `pip install -r requirements.txt`

**Port Already in Use**

- Change the port in `app.py`: `app.run(debug=True, port=5001)`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

- GitHub: [@shivansh-77](https://github.com/shivansh-77)

## 🙏 Acknowledgments

- Flask documentation and community
- Bootstrap for responsive design
- XAMPP for local development environment

⭐ If you found this project helpful, please give it a star!
"# flask-registration-app" 
"# flask-registration-app" 
