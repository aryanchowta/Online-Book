<<<<<<< HEAD
# Online-Book
An online book platform where users can log in, search for books, and download them instantly. A PDF copy of the selected book is automatically sent to the user’s email for easy access. Secure login, smart search, and seamless download experience.
=======
# Online Book Platform (Interview-focused)

Backend-focused eBook platform built with Flask + MySQL. Implements user auth, book listing, purchase flow, and emailing the purchased PDF. Suitable as an interview demo showing backend design, SQL joins, and transactional flows.

Quick setup

1. Copy `.env.example` to `.env` and fill values (DB credentials, mail server).
2. Install dependencies:

```cmd
python -m pip install -r requirements.txt
```

3. Create the database and tables (MySQL):

```cmd
mysql -u root -p < db_init.sql
```

4. Run the app:

```cmd
set FLASK_APP=app.py
set FLASK_ENV=development
flask run
```

Notes and features
- Uses SQLAlchemy models with explicit JOIN in `account` view to fetch purchases and book details together.
- Purchase flow creates a `purchases` record and emails the buyer a PDF attachment or a download link.
- Test suite uses SQLite in-memory file for CI-friendly testing of auth flows.

Suggested interview talking points
- Database schema design and normalization (users, books, purchases)
- How to scale email delivery and asset storage (S3 + signed URLs)
- Payment integration (Stripe) and security considerations
>>>>>>> 3016ff8e6045a6e89cd353019ba60dc124ac2bb2
