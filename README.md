# Customer Support Ticket API
GitHub Repository Documentation
A clean, modular REST API built with FastAPI and PostgreSQL to create, view, update, and manage 
customer support tickets.

## Tech Stack
- Language: Python 3.10+
- Framework: FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Validation: Pydantic
- Testing: Swagger UI / Postman

## Setup & Installation
1. Clone the repository:
   git clone https://github.com/yourusername/customer-support-api.git
   cd customer-support-api
2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate # macOS/Linux
3. Install dependencies:
   pip install -r requirements.txt
4. Configure PostgreSQL:
   CREATE DATABASE support_tickets_db;
   Add DATABASE_URL=postgresql://postgres:your_password@localhost:5432/support_tickets_db to .env
5. Run the API server:
   uvicorn app.main:app --reload
   Open http://127.0.0.1:8000/docs

## API Endpoints
- POST /tickets       -> Create a new support ticket (starts with status "Open")
- GET /tickets        -> Retrieve all support tickets
- GET /tickets/{id}   -> Retrieve a single ticket by ID
- PUT /tickets/{id}   -> Update an existing ticket
- DELETE /tickets/{id}-> Delete a ticket by ID

## Example Requests
### Create a Ticket (POST /tickets)

Request Body:
{
  "customer_name": "Rahul",
  "email": "rahul@gmail.com",
  "problem": "Order not delivered",
  "category": "Delivery"
}

Response (201 Created):
{
  "id": 1,
  "customer_name": "Rahul",
  "email": "rahul@gmail.com",
  "problem": "Order not delivered",
  "category": "Delivery",
  "status": "Open",
  "created_at": "2026-12-25T14:30:00Z"
}

### Update a Ticket (PUT /tickets/1)
Request Body:
{
  "status": "Resolved"
}