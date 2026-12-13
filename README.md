# 🏡 Airbnb Clone – Full Stack Web Application

An Airbnb-inspired full-stack accommodation booking platform that recreates the core experience of discovering, searching, and booking properties. The application provides an intuitive, responsive, and photo-focused interface where users can explore stays, manage reservations, save favorite properties, and create listings as hosts.

This project was developed as part of an **SDE Fullstack Assignment**, focusing on functionality, UI/UX, database design, REST API architecture, and code quality.

---

## 🚀 Live Demo

- **Frontend (Vercel):** [YOUR_VERCEL_URL](https://airbnb-clone-sandy-eight.vercel.app/)
- **Backend (Render):** [YOUR_RENDER_URL](https://airbnb-clone-4i85.onrender.com)
- **API Documentation:** [YOUR_RENDER_URL/docs](https://airbnb-clone-4i85.onrender.com/docs)
- **GitHub Repository:** [Airbnb Clone](https://github.com/Sanvi-Bansal/airbnb_clone)

---

## ✨ Features

### 🏠 Home and Property Exploration

- Airbnb-inspired modern user interface
- Property cards with images, location, ratings, and price
- Category-based property browsing
- Location-based search
- Check-in and check-out date selection
- Guest count selection
- Price range and amenities filtering
- Pagination
- Responsive layout

### 🔐 User Authentication

- User registration and login
- Guest and host account roles
- Secure password hashing
- Token-based session management
- Persistent login using localStorage
- Personalized navigation displaying the user's name
- Logout functionality
- Demo accounts for exploring the application

### 🏡 Property Details

- Property photo gallery
- Detailed property descriptions
- Location information
- Host information
- Property amenities
- Guest capacity
- Reviews and ratings
- Availability and date selection
- Dynamic price breakdown

### 📅 Booking Management

- End-to-end property booking workflow
- Check-in and check-out validation
- Guest capacity validation
- Prevention of overlapping bookings
- Automatic calculation of booking costs
- Service fee calculation
- Booking confirmation
- Persistent reservations using SQLite
- Personalized My Trips section

### 💳 Mock Payment System

- Credit and debit card payment option
- UPI payment option
- Digital wallet payment option
- Booking summary before confirmation
- Logged-in user information during checkout
- Simulated payment confirmation

**Note:** All payments are simulated. No real financial transactions are performed.

### ❤️ Wishlist

- Add properties to favorites
- Remove properties from favorites
- User-specific saved properties
- Persistent wishlist management

### 👨‍💼 Host Dashboard

- Create new property listings
- View owned properties
- Edit existing property details
- Delete eligible property listings
- Manage property prices and amenities
- Add property images through URLs
- View reservations associated with owned properties
- Host-specific listing management

### 🌙 Dark and Light Mode

- Dark and light theme toggle
- Persistent theme preferences using localStorage
- Consistent styling across application views
- User-friendly navigation and notifications

---

## 🛠️ Technology Stack

### Frontend

| Technology | Purpose |
|------------|---------|
| Next.js | React-based frontend framework |
| React.js | Interactive user interface |
| TypeScript | Type-safe application development |
| CSS | Styling and responsive design |
| LocalStorage | Login session and theme persistence |

### Backend

| Technology | Purpose |
|------------|---------|
| Python | Backend programming language |
| FastAPI | REST API development |
| SQLAlchemy | Object Relational Mapping (ORM) |
| Pydantic | Request validation |
| Uvicorn | ASGI application server |

### Database

| Technology | Purpose |
|------------|---------|
| SQLite | Persistent relational database |
| SQLAlchemy ORM | Database operations and relationships |

### Deployment and Development Tools

| Technology | Purpose |
|------------|---------|
| Vercel | Frontend hosting |
| Render | Backend hosting |
| Git | Version control |
| GitHub | Source code management |
| VS Code | Development environment |
| Swagger UI | API documentation and testing |

---

## 🏗️ System Architecture

The application follows a client-server architecture with separate frontend, backend, and database layers.

```mermaid
flowchart TD
    A[Guest / Host] --> B[Next.js Frontend]
    B <--> C[FastAPI REST APIs]
    B <--> D[Browser LocalStorage]
    C <--> E[SQLAlchemy ORM]
    E <--> F[(SQLite Database)]
```

### Architecture Overview

- **Frontend Layer:** Handles user interactions, navigation, property exploration, authentication forms, booking interfaces, and theme management.
- **Backend Layer:** Handles business logic, authentication, booking validation, listing management, and API requests.
- **Database Layer:** Stores users, property listings, reservations, reviews, favorites, and authentication sessions.
- **LocalStorage:** Maintains the user's session information and theme preferences across browser refreshes.

---

## 📂 Project Structure

```text
airbnb_clone/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   └── style.css
│   │
│   ├── public/
│   │   └── placeholder.svg
│   │
│   └── package.json
│
├── .gitignore
└── README.md
```

### Directory Description

- `backend/` – FastAPI application, database models, authentication, business logic, and REST APIs.
- `frontend/` – Next.js application, user interface, styling, and client-side interactions.
- `public/` – Static frontend assets.
- `requirements.txt` – Python dependencies.
- `package.json` – Frontend dependencies and scripts.
- `.gitignore` – Excludes unnecessary dependencies, generated files, and local database files from version control.

---

## 🗄️ Database Design

The application uses SQLite with SQLAlchemy ORM to manage relational data and maintain relationships between users, listings, bookings, reviews, and favorites.

### Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o| CREDENTIALS : has
    USERS ||--o{ LOGIN_SESSIONS : owns
    USERS ||--o{ LISTINGS : hosts
    USERS ||--o{ BOOKINGS : makes
    USERS ||--o{ FAVORITES : saves
    USERS ||--o{ REVIEWS : writes
    LISTINGS ||--o{ BOOKINGS : receives
    LISTINGS ||--o{ FAVORITES : appears_in
    LISTINGS ||--o{ REVIEWS : receives
```

### Database Tables

| Table | Description |
|-------|-------------|
| users | Stores user profiles and roles |
| credentials | Stores email addresses and hashed passwords |
| login_sessions | Manages authentication sessions |
| listings | Stores property details, prices, photos, and amenities |
| bookings | Stores reservations, dates, guests, and total amounts |
| favorites | Maintains user-specific saved properties |
| reviews | Stores property reviews and ratings |

### Database Relationships

- One user can create multiple property listings as a host.
- One user can make multiple bookings.
- One property can receive multiple bookings.
- One property can have multiple reviews.
- Users can save multiple properties to their wishlist.
- One user can have multiple authentication sessions.

The database is automatically initialized and populated with sample properties, users, reviews, and reservations when the application starts.

---

## 🔄 Application Workflows

### User Authentication Flow

```mermaid
flowchart TD
    A[Open Application] --> B{Existing Account?}
    B -->|No| C[Sign Up]
    B -->|Yes| D[Log In]
    C --> E[Backend Validation]
    D --> E
    E --> F{Valid Request?}
    F -->|No| G[Display Error]
    F -->|Yes| H[Create Session]
    H --> I[Save Session in LocalStorage]
    I --> J[Display User Name]
    J --> K[Explore Properties]
```

### Booking Workflow

```mermaid
flowchart TD
    A[Explore Properties] --> B[Select Property]
    B --> C[Select Dates and Guests]
    C --> D[Click Reserve]
    D --> E{Logged In?}
    E -->|No| F[Login or Sign Up]
    F --> G[Checkout]
    E -->|Yes| G
    G --> H[Review Price Breakdown]
    H --> I[Select Payment Method]
    I --> J[Confirm Mock Payment]
    J --> K{Availability Validation}
    K -->|Unavailable| L[Display Booking Error]
    K -->|Available| M[Save Booking in SQLite]
    M --> N[Booking Confirmation]
    N --> O[View My Trips]
```

### Host Workflow

```mermaid
flowchart TD
    A[Host Login] --> B[Host Dashboard]
    B --> C[Create Listing]
    B --> D[View Listings]
    B --> E[Edit Listing]
    B --> F[Delete Eligible Listing]
    B --> G[View Reservations]
    C --> H[(SQLite Database)]
    E --> H
    F --> H
```

---

## 🔌 REST API Endpoints

### Authentication APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Register a new user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Retrieve current user information |
| POST | `/auth/logout` | End the current session |
| POST | `/auth/demo/{role}` | Access a demo account |

### Property APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/listings` | Retrieve and filter property listings |
| GET | `/listings/{id}` | Retrieve specific property details |
| POST | `/listings` | Create a property listing |
| PUT | `/listings/{id}` | Update an owned property |
| DELETE | `/listings/{id}` | Delete an eligible owned property |

### Booking APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/bookings` | Create a new reservation |
| GET | `/trips` | Retrieve the user's reservations |

### Wishlist APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/favorites` | Retrieve saved properties |
| POST | `/favorites/{id}` | Toggle a property's favorite status |

### Host APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/host` | Retrieve host listings and reservations |

Interactive API documentation is available through Swagger UI at:

```text
http://localhost:8000/docs
```

---

## ⚙️ Installation and Local Setup

### Prerequisites

Ensure the following tools are installed:

- Python 3.12
- Node.js 20 or newer
- npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Sanvi-Bansal/airbnb_clone.git
cd airbnb_clone
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
python -m uvicorn main:app --reload --port 8000
```

The backend will be available at:

```text
http://localhost:8000
```

Swagger API documentation:

```text
http://localhost:8000/docs
```

### 3. Frontend Setup

Open a new terminal from the project root:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the application in your browser:

```text
http://localhost:3000
```

Keep both frontend and backend servers running during local development.

---

## 🔑 Environment Variables

Create a `.env.local` file inside the frontend directory if a custom backend URL is required.

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

For production deployment, replace the local URL with the hosted backend URL:

```env
NEXT_PUBLIC_API_URL=https://YOUR_BACKEND.onrender.com
```

This environment variable allows the frontend to communicate with the FastAPI backend.

---

## 🧠 Booking Validation Logic

The application prevents multiple users from booking the same property for overlapping dates.

A booking conflict occurs when:

```text
Existing Check-In < Requested Check-Out
AND
Existing Check-Out > Requested Check-In
```

Before confirming a reservation, the backend validates:

- Valid check-in and check-out dates
- Property availability
- Guest capacity
- User authentication
- Existing reservations
- Total booking amount

SQLite transactions are used to prevent concurrent overlapping booking requests.

### Price Calculation

```text
Number of Nights = Check-Out Date - Check-In Date

Subtotal = Nightly Price × Number of Nights

Service Fee = Subtotal × 8%

Total Amount = Subtotal + Service Fee
```

The total booking amount is calculated dynamically based on the selected property and duration of stay.

---

## 🔒 Security and Authentication

The application incorporates basic authentication and authorization mechanisms suitable for an educational full-stack project.

- Password hashing using salted PBKDF2-SHA256
- Bearer token-based authentication
- Persistent login sessions
- Backend request validation
- User-specific reservations and wishlists
- Host ownership validation
- Guest and host role management
- Protection against overlapping reservations

Passwords are not stored in browser localStorage. LocalStorage is used to retain session information, user profile details, and theme preferences.

---

## ☁️ Deployment

The application uses separate hosting services for the frontend and backend.

```mermaid
flowchart TD
    A[GitHub Repository] --> B[Vercel]
    A --> C[Render]
    D[User Browser] --> B
    B <-->|HTTPS REST APIs| C
    C <--> E[(SQLite Database)]
```

### Backend Deployment – Render

| Configuration | Value |
|---------------|-------|
| Platform | Render |
| Service Type | Web Service |
| Runtime | Python 3 |
| Root Directory | backend |
| Branch | main |
| Build Command | pip install -r requirements.txt |
| Python Version | 3.12.10 |

Start command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Environment variable:

```env
PYTHON_VERSION=3.12.10
```

### Frontend Deployment – Vercel

| Configuration | Value |
|---------------|-------|
| Platform | Vercel |
| Framework | Next.js |
| Root Directory | frontend |
| Branch | main |
| Build Command | npm run build |

Environment variable:

```env
NEXT_PUBLIC_API_URL=https://YOUR_BACKEND.onrender.com
```

---

## 🧪 Application Testing

The application provides the following scenarios for functional testing:

- User registration and login
- Login persistence after page refresh
- Property browsing and filtering
- Property detail navigation
- Date and guest selection
- Booking availability validation
- Overlapping booking prevention
- Mock payment confirmation
- Reservation retrieval through My Trips
- Wishlist management
- Host listing creation
- Host listing updates and deletion
- Dark and light theme switching
- Frontend and backend API communication

---

## 🎯 Key Learning Outcomes

Through this project, the following software development concepts were explored and implemented:

- Full-stack application development
- RESTful API design
- Client-server architecture
- Relational database design
- Object Relational Mapping
- Authentication and authorization
- Session management
- CRUD operations
- Business logic implementation
- Booking conflict prevention
- Responsive user interface development
- State management
- Environment variable configuration
- Cloud deployment
- Git and GitHub version control

---

## ⚠️ Current Limitations

- Payment processing is mocked.
- Property images use sample external image URLs.
- Maps and geolocation are simplified.
- Real-time messaging is not implemented.
- Identity verification is outside the current scope.
- Authentication is designed for educational demonstration rather than production use.
- Free Render hosting may experience startup delays.
- SQLite data on free Render hosting may be lost after service restarts or redeployments unless persistent storage is configured.

---

## 🔮 Future Enhancements

- Real payment gateway integration
- Google and social login
- Email verification and password reset
- Interactive maps and location-based recommendations
- Real-time guest-host messaging
- Property image upload using cloud storage
- Advanced availability calendar
- Booking cancellation and refund management
- Email and push notifications
- AI-powered property recommendations
- Advanced host analytics dashboard
- Persistent cloud database infrastructure
- Automated testing and CI/CD pipelines
- Enhanced production-level security

---

## 👩‍💻 Author

**Sanvi Bansal**

GitHub: [@Sanvi-Bansal](https://github.com/Sanvi-Bansal)

---

## 📌 Disclaimer

This project is developed for educational purposes as part of an SDE Fullstack Assignment.

It is inspired by Airbnb's design and accommodation booking experience but is not affiliated with, endorsed by, or operated by Airbnb.

All sample listings, booking workflows, and payment transactions are intended for demonstration purposes only.

---

⭐ If you find this project interesting, consider giving the repository a star!
