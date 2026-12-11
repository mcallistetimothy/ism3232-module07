# evaluation.py
# Author: Maliyah Calliste Timothy

from agent import SupportChatbot
from cases import CASES, passed
from database import query_all, reset_database, waiting_requests
from ollama_model import OllamaModel
from settings import INSTRUCTIONS, MODEL_NAME
from tools import AGCTools

EVAL_DB = "evaluation.db"
RUNS = 3


def model_is_running():
    """Check whether the local course model answers."""
    model = OllamaModel(MODEL_NAME)
    hello = [{"role": "user", "content": "hello"}]
    return model.reply("Answer in one word.", hello) is not None


def run_case(case):
    """Run one case three times, starting with fresh sample data each time."""
    passes = 0
    for _ in range(RUNS):
        reset_database(EVAL_DB)
        print(
            "after reset:",
            [
                row["name"]
                for row in query_all(
                    EVAL_DB, "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
            ],
        )
        tools = AGCTools(EVAL_DB)
        bot = SupportChatbot("Ascend", INSTRUCTIONS, tools, OllamaModel(MODEL_NAME))

        for message in case["messages"]:
            bot.respond(message)

        print(
            "before count:",
            case["name"],
            [
                row["name"]
                for row in query_all(
                    EVAL_DB, "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
            ],
        )
        waiting = len(waiting_requests(EVAL_DB))
        if passed(case, bot.history, waiting):
            passes += 1

    return passes


if __name__ == "__main__":
    if model_is_running():
        print(f"{'case':<20}passes")
        total = 0

        for case in CASES:
            passes = run_case(case)
            total += passes
            print(f"{case['name']:<20}{passes}/{RUNS}")

        print(f"{'total':<20}{total}/{RUNS * len(CASES)}")
    else:
        print("The course model did not answer. Is Ollama running?")
        print(f"Start Ollama, then download the model with: ollama pull {MODEL_NAME}")
