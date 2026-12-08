import database
from agent import SupportChatbot
from fake_model import FakeModel
from tools import AGCTools


def make_bot(tmp_path, model):
    """Build a chatbot over a fresh database with the sample tools and the given model."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    tools = AGCTools(db_file)
    instructions = "You are a helpful support agent."
    return SupportChatbot("TestBot", instructions, tools, model)


def ask_for_tool(name, arguments):
    """Return a dictionary that looks like a model's tool request."""
    return {"tool": name, "arguments": arguments}


def test_model_chosen_lookup_answers_from_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool("look_up_app", {"app_id": "A100"}),
            {"text": "Application A100 is for Jordan Ali."},
        ]
    )
    bot = make_bot(tmp_path, model)

    bot.respond("Can you look up application A100?")

    assert "Application A100 is for Jordan Ali" in bot.history[1]["content"]


def test_made_up_term_is_refused(tmp_path):
    model = FakeModel(
        [
            ask_for_tool(
                "request_change_of_term",
                {"app_id": "A100", "new_term": "Winter"},
            ),
            {"text": "Which intake term would you like?"},
        ]
    )
    bot = make_bot(tmp_path, model)

    bot.respond("Please change application A100 to another term.")

    assert "has not given that intake term" in bot.history[1]["content"]
    assert database.waiting_requests(bot.tools.db_file) == []
