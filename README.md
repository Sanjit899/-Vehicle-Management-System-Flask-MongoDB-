.

🚗 Vehicle Management System (Flask + MongoDB)

A full-stack Vehicle Management System built using Flask (Python) and MongoDB, designed for real-world usage, freelance delivery, and portfolio projects.
The system supports Admin & User roles, vehicle CRUD operations, image uploads, admin dashboard, demo payment system, and modern UI features like dark/light mode.

📌 Features
🔐 Authentication & Roles

User Registration & Login

Secure password hashing

Role-based access:

Admin
User

🚘 Vehicle Management

Add / Edit / Delete vehicles (Admin)

View vehicle records (Admin & User)

Upload and display vehicle images

Image preview with fallback handling

🧑‍💼 Admin Dashboard

Total users count

Total vehicles count

Total contact messages

Quick admin actions

💬 Contact & Messaging

Users can send messages to Admin

Admin can view all contact messages

Search/filter messages

💳 Payment System (Demo)

Basic & Pro plans

Demo payment success (easy to extend to Razorpay)

Plan-based feature access

🎨 UI & UX

Inline CSS & JavaScript (single-file templates)

Dark / Light mode toggle

Responsive & modern design

Confirmation dialogs & image previews


🛠️ Tech Stack
Layer	Technology
Backend	Python Flask
Database	MongoDB (Local)
Frontend	HTML, CSS, JavaScript (Jinja2)
Security	Werkzeug Password Hashing
File Storage	Local (static/images)

📁 Project Structure
vehicle_management_system/
│
├── app.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── add_vehicle.html
│   ├── edit_vehicle.html
│   ├── payment.html
│   ├── admin_dashboard.html
│   ├── contact_messages.html
│
├── static/
│   └── images/
│       ├── default.png
│       └── uploaded_vehicle_images.png
│
├── venv/
└── README.md

🗄️ Database Schema (MongoDB)
🔹 users
{
  "username": "admin",
  "password": "hashed_password",
  "role": "admin",
  "plan": "pro"
}

🔹 vehicles
{
  "vehicle_number": "AS-01-AB-1234",
  "owner_name": "John Doe",
  "vehicle_type": "Car",
  "model": "Swift",
  "year": "2023",
  "image": "car.png"
}

🔹 contacts
{
  "name": "User Name",
  "email": "user@email.com",
  "message": "Hello Admin"
}

2️⃣ Create Virtual Environment
python -m venv venv

Activate:
Windows
venv\Scripts\activate

3️⃣ Install Dependencies
pip install flask pymongo werkzeug

4️⃣ Start MongoDB
Make sure MongoDB is running locally:- mongodb://localhost:27017/

5️⃣ Run the Application
python app.py

Open in browser:- http://127.0.0.1:5000


⭐ Support

If you like this project:

⭐ Star the repository

🍴 Fork it

🛠️ Improve & contribute


📜 License

This project is licensed for educational, portfolio, and freelance use.





