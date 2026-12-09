import database


def make_db(tmp_path):
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return db_file


def test_create_tables_twice_adds_no_rows(tmp_path):
    db_file = make_db(tmp_path)
    database.create_tables(db_file)
    assert len(database.query_all(db_file, "SELECT * FROM applications")) == 5
    assert len(database.query_all(db_file, "SELECT * FROM programs")) == 5


def test_find_app_needs_exact_id(tmp_path):
    db_file = make_db(tmp_path)
    assert database.find_app(db_file, "A100")["student_name"] == "Jordan Ali"
    assert database.find_app(db_file, "A10") is None


def test_sql_in_an_app_id_is_just_test(tmp_path):
    db_file = make_db(tmp_path)
    assert database.find_app(db_file, "A100' OR '1'='1") is None


def test_change_request(tmp_path):
    db_file = make_db(tmp_path)
    number = database.add_change_request(db_file, "A100", "Fall")

    assert number == 1
    assert database.find_request(db_file, number)["status"] == "waiting"
    assert database.find_app(db_file, "A100")["intake_term"] == "Summer"


def test_approval_changes_term_only_once(tmp_path):
    db_file = make_db(tmp_path)
    number = database.add_change_request(db_file, "A100", "Fall")

    assert database.approve_request(db_file, number) == "Request 1 approved."
    assert database.find_app(db_file, "A100")["intake_term"] == "Fall"
    assert database.approve_request(db_file, number) == "Request 1 is already approved."
    assert database.waiting_requests(db_file) == []


def test_rejection_does_not_change_term(tmp_path):
    db_file = make_db(tmp_path)
    number = database.add_change_request(db_file, "A100", "Fall")

    assert database.reject_request(db_file, number) is True
    assert database.find_app(db_file, "A100")["intake_term"] == "Summer"
    assert database.approve_request(db_file, number) == "Request 1 is already rejected."


def test_apps_by_term(tmp_path):
    db_file = make_db(tmp_path)

    report = database.apps_by_term(db_file)

    assert {row["intake_term"]: row["count"] for row in report} == {
        "Fall": 2,
        "Summer": 3,
    }


def test_set_app_status_changes_selected_app(tmp_path):
    db_file = make_db(tmp_path)

    database.set_app_status(db_file, "A100", "payment received")

    assert database.find_app(db_file, "A100")["status"] == "payment received"


def test_set_app_status_leaves_other_apps_alone(tmp_path):
    db_file = make_db(tmp_path)

    database.set_app_status(db_file, "A100", "payment received")

    assert database.find_app(db_file, "A102")["status"] == "application received"
