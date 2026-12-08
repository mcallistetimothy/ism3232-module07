import database
from tools import AGCTools


def make_tools(tmp_path):
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return AGCTools(db_file)


def applicant(text):
    return [{"role": "user", "content": text}]


def test_application_id_inside_sentence(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "look_up_app",
        {"app_id": "Where is A100?"},
        applicant("Where is A100?"),
    )
    assert "Application A100 is for Jordan Ali" in reply


def test_term_change_waits_for_staff(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "request_change_of_term",
        {"app_id": "A100", "new_term": "Fall"},
        applicant("I want to change A100 to Fall"),
    )
    assert (
        "Change request 1 for application A100 to change intake term to Fall has been submitted."
        in reply
    )
    assert database.find_app(tools.db_file, "A100")["intake_term"] == "Summer"
    assert database.find_request(tools.db_file, 1)["status"] == "waiting"


def test_unknown_tool_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    assert "is not available" in tools.run("delete_app", {}, []).lower()


def test_missing_value_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "request_change_of_term",
        {"app_id": "A100"},
        applicant("Change application A100 to Fall"),
    )
    assert "new intake term is missing" in reply
