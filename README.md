# Simple Invoicing Application

A robust Django-based REST API for service-based SMEs to generate professional PDF invoices and manage client relationships.

## Features

- **User Management**: Custom profile with Business Name, Logo, and Banking Details.
- **Authentication**: Secure JWT-based authentication.
- **Client Management**: CRM for tracking client details.
- **Invoice Generation**: Create invoices with auto-generated numbers, discounts, and automatic totals validation.
- **PDF Generation**: Professional PDF invoices using `WeasyPrint`.
- **WhatsApp Sharing**: Generate "Click to Chat" links to share invoices directly with clients.

## Tech Stack

- **Backend**: Django, Django REST Framework
- **Database**: SQLite (Development) / MySQL or PostgreSQL (Production ready)
- **PDF Engine**: WeasyPrint
- **Authentication**: SimpleJWT

## Setup Instructions

1.  **Clone the repository**:

    ```bash
    git clone <repository-url>
    cd invoicing-application
    ```

2.  **Create and Activate Virtual Environment**:

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

    _Note: `WeasyPrint` requires GTK3 libraries. On Windows, you may need to install the GTK3 runtime manually if you encounter errors._

4.  **Environment Setup**:
    Copy `.env.example` to `.env` and configure your settings:

    ```bash
    cp .env.example .env
    ```

5.  **Run Migrations**:

    ```bash
    python manage.py migrate
    ```

6.  **Start Server**:
    ```bash
    python manage.py runserver
    ```

## API Documentation

See `walkthrough.md` (if included) or explore the API at `http://localhost:8000/api/`.

### Key Endpoints

- `POST /api/auth/register/` - Register new business
- `POST /api/auth/token/` - Login
- `GET/POST /api/clients/` - Manage Clients
- `GET/POST /api/invoices/` - Create/List Invoices
- `GET /api/invoices/{id}/generate_pdf/` - Download Invoice PDF
- `POST /api/invoices/{id}/share/` - Get WhatsApp Share Link

## License

MIT
