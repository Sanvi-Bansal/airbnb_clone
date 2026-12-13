# Airbnb-inspired stays marketplace
Educational demo, not affiliated with Airbnb. Next.js + TypeScript, FastAPI, SQLAlchemy, SQLite.

## Run locally (Windows / PowerShell)
Open two terminals in the extracted project.

Terminal 1:
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn main:app --reload --port 8000
```
Terminal 2:
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:3000. API docs: http://localhost:8000/docs. Database seeds automatically on first start. Guest Alex (ID 1); hosts Priya (2) and Sam (3). Use Become a host to switch to the host dashboard. No real payments or authentication.

## Architecture and schema
Browser -> REST JSON -> FastAPI -> SQLAlchemy -> SQLite. Users own listings and make bookings; listings have many bookings and reviews; favorites join users and listings with a composite primary key. Photos and amenities are JSON arrays. Booking intervals are half-open [check-in, checkout); SQLite BEGIN IMMEDIATE serializes booking writes to prevent double booking. Prices are integer INR, service fee 8%. Deletion is blocked for listings with bookings to preserve trip history. Mock user IDs are not secure authentication.

## Demo walkthrough
Search by location, dates and guests; choose a category or filter; open a listing; choose available dates; reserve and confirm; see My Trips. Save a favorite. Open host dashboard, create a listing using photo URLs, edit it, then delete it if it has no bookings.

## Deployment
Deploy backend on a Python host with persistent disk (run `uvicorn main:app --host 0.0.0.0 --port $PORT`). Deploy frontend on a Next.js host, set NEXT_PUBLIC_API_URL to the public backend HTTPS URL before building. Use persistent storage for backend/airbnb.db. No live deployment is included. Restrict CORS and implement real authentication before production use.

## Verification and limitations
Backend smoke-tested locally for browse, detail, booking, overlap rejection, trips, favorites and host retrieval. Frontend dependencies could not be installed in the build environment, so frontend compilation and browser behavior remain unverified. Seed photos reference Unsplash URLs (internet required; individual URLs not verified); a local illustration is available as fallback. Galleries use sample property photos, not verified photos of actual listings. Map is a placeholder; date selection uses native date inputs and lists unavailable intervals. Visual similarity is approximate, not a verified pixel-perfect copy.

## Account and theme update
Sign up as guest or host, or use the explicitly shared demo accounts from the login modal. Existing SQLite data is retained; new credential and session tables are created at startup. Passwords use salted PBKDF2. Bearer sessions are stored in browser localStorage for this educational demo; production deployment needs HTTPS, session expiry, rate limiting and secure cookie handling. Theme preference persists locally. Restart both servers after replacing source files.

## V3 update
The browser stores the current user profile and session token in localStorage; passwords are never stored there. Registration and login require the running FastAPI server. Login during reservation resumes checkout. Checkout offers mock card, UPI and wallet options; no real payment data is collected. Bookings remain in SQLite. To update V2, stop the frontend and replace frontend/app/page.tsx and frontend/app/style.css, then restart npm run dev. Backend source is unchanged from V2.
