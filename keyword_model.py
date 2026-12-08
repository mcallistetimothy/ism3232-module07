# keyword_model.py
# Author: Maliyah Timothy


class KeywordModel:
    """A stand-in model that decides with keyword rules. It needs no AI."""

    def decide(self, instructions, history, tools):
        """Return a reply or a tool request, based on the last message."""
        last = history[-1]

        if last["role"] == "tool":
            return {"text": last["content"]}

        text = last["content"].lower()

        if "application" in text or "app " in text:
            return {
                "tool": "look_up_app",
                "arguments": {"app_id": last["content"]},
            }

        if "program" in text:
            return {
                "tool": "look_up_program",
                "arguments": {"program_code": last["content"]},
            }

        if "hello" in text:
            return {"text": "Hello! How can I help you today?"}

        return {
            "text": "I'm not sure how to help with that. "
            "I can look up an application or a program."
        }
