# StockFlow 2.0

A RESTful Inventory Management API built using **FastAPI, PostgreSQL, SQLAlchemy, and Docker**.

StockFlow helps manage products, categories, suppliers, stock transactions, and sales through REST API endpoints.

## 🚀 Features

- **Product Management** – Create, view, update, and delete products.
- **Category Management** – Organize products into categories.
- **Supplier Management** – Store and manage supplier information.
- **Stock Management** – Track stock IN and OUT transactions.
- **Sales Management** – Record sales and automatically update product stock.
- **Sales Summary** – View total sales, quantity sold, and revenue.
- **Database Integration** – PostgreSQL with SQLAlchemy ORM.
- **API Documentation** – Interactive API documentation using Swagger UI.
- **Docker Support** – Run the application and database using Docker Compose.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Request and response validation |
| Docker | Containerization |
| Docker Compose | Multi-container management |

## 📁 Project Structure

```text
StockFlow/
│
├── app/
│   ├── database/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── sale.py
│   │   ├── stock_transaction.py
│   │   └── supplier.py
│   │
│   ├── routers/
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── sales.py
│   │   ├── stock.py
│   │   └── supplier.py
│   │
│   ├── schemas/
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── sale.py
│   │   ├── stock_transaction.py
│   │   └── supplier.py
│   │
│   └── main.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## ⚙️ Run Using Docker

### 1. Clone the repository

```bash
git clone https://github.com/gopalampraneeth/StockFlow.git
cd StockFlow
```

### 2. Create a `.env` file

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=flow_db
DATABASE_URL=postgresql+psycopg2://postgres:your_password@db:5432/flow_db
```

Replace `your_password` with your PostgreSQL password.

### 3. Build and start containers

```bash
docker compose up --build
```

### 4. Open Swagger documentation

Visit:

```text
http://localhost:8000/docs
```

Use Swagger UI to explore and test the API endpoints.

## 📌 API Modules

| Module | Operations |
|---|---|
| Products | Create, Read, Update, Delete |
| Categories | Create, Read, Update, Delete |
| Suppliers | Create, Read, Update, Delete |
| Stock | Stock IN, Stock OUT, Transaction History |
| Sales | Create Sale, View Sales, Sales Summary |

## 🎯 Project Objective

The objective of StockFlow is to develop a backend inventory management system that demonstrates REST API development, database integration, data validation, stock tracking, and containerization.

## 👨‍💻 Author

**Gopalam Praneeth**

GitHub: [@gopalampraneeth](https://github.com/gopalampraneeth)
