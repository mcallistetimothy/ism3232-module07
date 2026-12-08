# fallback_model.py
# Author: Maliyah Timothy


class FallbackModel:
    """Use a second model when the first model has no answer."""

    def __init__(self, first_model, second_model):
        """Store the two models in the order they should be tried."""
        self.first_model = first_model
        self.second_model = second_model

    def decide(self, instructions, history, tools):
        """Ask the first model, then use the second if it returns None."""
        decision = self.first_model.decide(instructions, history, tools)

        if decision is not None:
            return decision

        return self.second_model.decide(instructions, history, tools)
