# main.py
# Author: Maliyah Timothy

from agent import SupportChatbot
from database import (
    all_apps,
    approve_request,
    create_tables,
    reject_request,
    waiting_requests,
)
from keyword_model import KeywordModel
from settings import DB_FILE, INSTRUCTIONS
from tools import AGCTools


def main():
    create_tables(DB_FILE)
    bot = SupportChatbot(
        "AGC Assistant",
        INSTRUCTIONS,
        AGCTools(DB_FILE),
        KeywordModel(),
    )

    print("Type a message, or type quit to stop.")
    user_message = input("You: ")
    while user_message.lower() != "quit":
        print(f"{bot.name}: {bot.respond(user_message)}")
        user_message = input("You: ")

    print(f"Messages in this conversation: {len(bot.history)}")
    print("Staff review")
    for request in waiting_requests(DB_FILE):
        number = request["number"]
        print(
            f"Request {number}: application {request['app_id']} "
            f"to intake term {request['new_value']}"
        )
        answer = input("Approve? yes or no: ").strip().lower()
        if answer == "yes":
            print(approve_request(DB_FILE, number))
        elif answer == "no":
            print(reject_request(DB_FILE, number))
        else:
            print(f"Request {number} is still waiting.")

    for app in all_apps(DB_FILE):
        print(app["app_id"], app["intake_term"], app["status"])


if __name__ == "__main__":
    main()
