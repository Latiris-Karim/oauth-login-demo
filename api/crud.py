from database import Database

db = Database()


def get_user_by_email(email: str):
    rows = db.fetch_query(
        "SELECT * FROM users WHERE email = ? AND auth_provider = 'local'",
        (email,)
    )
    return rows[0] if rows else None


def get_user_by_google_sub(google_sub: str):
    rows = db.fetch_query(
        "SELECT * FROM users WHERE google_sub = ?",
        (google_sub,)
    )
    return rows[0] if rows else None


def create_google_user(email: str, google_sub: str):
    db.execute_query(
        """
        INSERT INTO users (email, auth_provider, google_sub)
        VALUES (?, 'google', ?)
        """,
        (email, google_sub)
    )


def get_all_quotes():
    return db.fetch_query("SELECT * FROM quotes")

