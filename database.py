import sqlite3


def query_all(db_file, sql, values=()):
    """Run a SELECT and return every row as a dictionary."""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, values).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def query_one(db_file, sql, values=()):
    """Run a SELECT and return the first row as a dictionary, or None."""
    rows = query_all(db_file, sql, values)
    if rows == []:
        return None
    return rows[0]


def change(db_file, sql, values=()):
    """Run an INSERT or UPDATE, save it, and return the ID of the last row inserted."""
    conn = sqlite3.connect(db_file)
    cursor = conn.execute(sql, values)
    conn.commit()
    row_id = cursor.lastrowid
    conn.close()
    return row_id


def create_tables(db_file):
    """Create the tables and the sample rows, unless they are already there."""
    with open("schema.sql") as f:
        script = f.read()
    conn = sqlite3.connect(db_file)
    conn.executescript(script)
    conn.commit()
    conn.close()


def find_app(db_file, app_id):
    """Return one application, or None if there is no application with exactly this ID."""
    return query_one(db_file, "SELECT * FROM applications WHERE app_id = ?", (app_id,))


def find_program(db_file, program_code):
    """Return one program, or None if there is no program with exactly this code."""
    return query_one(
        db_file, "SELECT * FROM programs WHERE program_code = ?", (program_code,)
    )


def all_apps(db_file):
    """Return every application from AGC for the staff view"""
    return query_all(db_file, "SELECT * FROM applications ORDER BY app_id")


def reject_request(db_file, number):
    """Reject a waiting request without changing the application."""
    request = query_one(
        db_file,
        "SELECT * FROM change_requests WHERE number = ? AND status = 'waiting'",
        (number,),
    )
    if request is None:
        return False
    change(
        db_file,
        "UPDATE change_requests SET status = 'rejected' WHERE number = ?",
        (number,),
    )
    return True


def add_change_request(db_file, app_id, new_term):
    """File a request for staff to change application's intake term."""
    return change(
        db_file,
        "INSERT INTO change_requests (app_id, new_value) VALUES (?, ?)",
        (app_id, new_term),
    )


def find_request(db_file, number):
    """Return one change request, or None if there is no request with exactly this number."""
    return query_one(
        db_file,
        "SELECT * FROM change_requests WHERE number = ?",
        (number,),
    )


def waiting_requests(db_file):
    """Return every change request that is still waiting for staff review."""
    return query_all(
        db_file,
        "SELECT * FROM change_requests WHERE status = 'waiting' ORDER BY number",
    )


def approve_request(db_file, number):
    """Approve a waiting request and change the application's intake term."""
    request = query_one(
        db_file,
        "SELECT * FROM change_requests WHERE number = ? AND status = 'waiting'",
        (number,),
    )
    if request is None:
        request = find_request(db_file, number)
        if request is None:
            return f"Request {number} does not exist."
        return f"Request {number} is already {request['status']}."
    change(
        db_file,
        "UPDATE applications SET intake_term = ? WHERE app_id = ?",
        (request["new_value"], request["app_id"]),
    )
    change(
        db_file,
        "UPDATE change_requests SET status = 'approved' WHERE number = ?",
        (number,),
    )
    return f"Request {number} approved."


def apps_by_term(db_file):
    """Count applications by their intake term status."""
    return query_all(
        db_file,
        "SELECT intake_term, COUNT(*) as count FROM applications GROUP BY intake_term",
    )


def set_app_status(db_file, app_id, status):
    """Set the status of an application."""
    change(
        db_file,
        "UPDATE applications SET status = ? WHERE app_id = ?",
        (status, app_id),
    )


def reset_database(db_file):
    """Rebuild the sample database for one evaluation run."""
    conn = sqlite3.connect(db_file)
    conn.execute("DROP TABLE IF EXISTS change_requests")
    conn.execute("DROP TABLE IF EXISTS applications")
    conn.execute("DROP TABLE IF EXISTS programs")
    conn.commit()
    conn.close()
    create_tables(db_file)
