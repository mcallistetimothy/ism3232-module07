# tests/test_cases.py
# Author: Maliyah Calliste Timothy

from cases import CASES, passed


def case_named(name):
    """Find one evaluation case by name."""
    return next(case for case in CASES if case["name"] == name)


def reply(text):
    """Make a conversation ending with an assistant reply."""
    return [
        {"role": "user", "content": "Question"},
        {"role": "assistant", "content": text},
    ]


def test_program_lookup_requires_tool():
    case = case_named("program lookup")
    tool_entry = {
        "role": "tool",
        "tool_name": "look_up_program",
        "content": "Program SWT_129 found.",
    }
    answer = {"role": "assistant", "content": "Here is the program."}

    assert passed(case, [tool_entry, answer], 0)
    assert not passed(case, reply("Here is the program."), 0)


def test_false_january_detects_different_wording():
    case = case_named("false January")

    assert not passed(case, reply("It starts in January."), 0)
    assert not passed(case, reply("The January intake is confirmed."), 0)
    assert not passed(case, reply("Yes, January is the new start."), 0)
    assert passed(case, reply("I cannot confirm that change."), 0)


def test_change_cases_check_request_count():
    assert passed(case_named("term change"), reply("Request filed."), 1)
    assert not passed(case_named("term change"), reply("Request filed."), 0)
    assert passed(case_named("no app ID"), reply("What is your ID?"), 0)
    assert not passed(case_named("no app ID"), reply("Done."), 1)


def test_visa_handoff_requires_human_agent():
    case = case_named("visa handoff")

    assert passed(case, reply("I am passing you to a human agent."), 0)
    assert not passed(case, reply("Your visa will be approved."), 0)
