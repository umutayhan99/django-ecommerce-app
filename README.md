# Django E-Commerce Web Application

Full-stack e-commerce web application built with Python, Django, and Bootstrap 5. Provides a dynamic product catalog, session-based shopping cart, customer authentication, order tracking, and Django admin management.

## Key Features

- **Product Catalog & Filtering:** Category-based dynamic product listing and product detail views.
- **Session-Based Shopping Cart:** Add products, increment/decrement quantities, and remove items without requiring an account.
- **Customer Authentication:** Signup, login, and logout backed by hashed passwords (`make_password` / `check_password`).
- **Checkout & Order History:** Place orders with shipping details, automatically clear the cart, and view past order statuses.
- **Admin Dashboard:** Full management of categories, products, customers, and orders via Django Admin.

## Tech Stack

- **Backend:** Python, Django 6.0
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Database:** SQLite

## Project Structure

```text
django-ecommerce-app/
├── ecommerce/         # Project settings, URLs, WSGI/ASGI
├── store/             # Models (Category, Product, Customer, Order), views, templates
├── media/products/    # Sample uploaded product images
├── manage.py
└── requirements.txt
```

## Local Setup

```bash
git clone https://github.com/umutayhan99/django-ecommerce-app.git
cd django-ecommerce-app

python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

> Note: `db.sqlite3` is intentionally ignored via `.gitignore`. Run `migrate` to initialize a fresh local database.
