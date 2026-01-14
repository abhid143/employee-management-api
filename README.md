will seriously impress Habot panel.

🏢 Habot Employee Management API

A secure RESTful API built using FastAPI + PostgreSQL for managing employees in a company.
This project supports CRUD operations, JWT authentication, filtering, pagination, validation, and error handling.

🚀 Features

✅ JWT Token Authentication
✅ Create, Read, Update, Delete Employees
✅ Email validation & uniqueness check
✅ Filtering by department & role
✅ Pagination (10 records per page)
✅ Proper HTTP status codes
✅ Secure endpoints (only authenticated users)
✅ Auto API docs using Swagger

🛠️ Tech Stack

Python 3.10+
FastAPI
PostgreSQL
SQLAlchemy
JWT Authentication
Uvicorn

⚙️ Setup Instructions (Local)

1️⃣ Clone Project & Create Virtual Env
python -m venv venv
venv\Scripts\activate

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run Server
uvicorn app.main:app --reload

Server will start at:
http://127.0.0.1:8000

Swagger Docs:
http://127.0.0.1:8000/docs

✨Authentication

>>POST /api/v1/auth/login
{
  "username": "admin",
  "password": "admin"
}
>>Copy token → Postman → Authorization → Bearer Token

✨APIs

POST /api/v1/employees/ → Create
GET /api/v1/employees/ → List (pagination + filter)
GET /api/v1/employees/{id} → Get one
PUT /api/v1/employees/{id} → Update
DELETE /api/v1/employees/{id} → Delete

✨Filtering
/api/v1/employees/?department=HR
/api/v1/employees/?role=Developer

✨Status Codes

201 → Created
400 → Bad Request
401 → Unauthorized
404 → Not Found
204 → Deleted

## 🧪 Tests Status

All APIs have been tested using **pytest** and Postman.  
✅ **All tests passed successfully**.  
- Authentication (JWT)  
- Create Employee 
- List Employees with pagination & filtering  
- Retrieve Employee  
- Update Employee 
- Delete Employee 
- Duplicate email validation  
- Unauthorized access   



Author
Abhishek Kumar