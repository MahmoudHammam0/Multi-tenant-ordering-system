# Multi-Tenant Ordering System

Django-based multi-tenant application for managing company orders and products.

## Features
- Multi-tenant architecture with company isolation
- Role-based access control (Admin, Operator, Viewer)
- Product management with soft deletion
- Order creation and tracking
- CSV export functionality
- REST API with token authentication

## Tech Stack
- Python 3.12
- Django 4.2
- MySQL latest
- Docker & Docker Compose
- Django REST Framework

## Setup Instructions

1. **Clone the repository**
```bash
   git clone <your-repo-url>
   cd <project-directory>
```

2. **Build and run with Docker**
```bash
   docker compose up --build
```

3. **Access the application**
   - Web interface: http://localhost:8000
   - Admin panel: http://localhost:8000/admin

4. **Load demo data**
```bash
   docker compose exec web python manage.py populate_demo_data
```

## Demo Users

| Username | Password | Company | Role |
|----------|----------|---------|------|
| admin1 | pass123 | TechCorp | Admin |
| operator1 | pass123 | TechCorp | Operator |
| viewer1 | pass123 | TechCorp | Viewer |

## API Endpoints

All API endpoints require authentication via Token.

### Authentication
```bash
# Get your token
curl -X POST http://localhost:8000/api-token-auth/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin1", "password": "pass123"}'

# Use token in requests
curl -H "Authorization: Token YOUR_TOKEN_HERE" http://localhost:8000/api/products/
```

### Products
- `GET /api/products/` - List active products (all roles)
- `POST /api/products/` - Create product (Admin/Operator only)
- `DELETE /api/products/` - Soft delete products (Admin/Operator only)
```json
  {"ids": [1, 2, 3]}
```

### Orders
- `GET /api/orders/` - List company orders (all roles)
- `POST /api/orders/` - Create single or multiple orders (Admin/Operator only)
  
  **Single order:**
```json
  {
    "product": 1,
    "quantity": 5,
    "status": "pending"
  }
```
  
  **Multiple orders:**
```json
  [
    {"product": 1, "quantity": 5, "status": "pending"},
    {"product": 2, "quantity": 3, "status": "success"}
  ]
```

- `GET /api/orders/export/` - Export orders as CSV (all roles)

## Project Structure
```
├── core/           # User & Company models
├── products/       # Product management
├── orders/         # Order processing
├── templates/      # HTML templates
└── config/         # Django settings
```

## Constraints
- Orders can only include active products
- Quantity cannot exceed available stock
- Viewers cannot place orders
- Operators can only edit orders created today
- Email confirmations are logged to `order_logs.log`

