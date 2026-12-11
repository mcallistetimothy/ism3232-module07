import database


class AGCTools:
    """Customer-facing tools for AGC"""

    def __init__(self, db_file):
        self.db_file = db_file

    def tool_list(self):
        """Return the tools the model may request"""
        return [
            self.look_up_app,
            self.look_up_program,
            self.request_change_of_term,
            self.check_request,
        ]

    def look_up_app(self, app_id):
        """Look up an application by ID.

        Args:
            app_id: An application ID string, e.g. A100
        """
        for word in app_id.upper().split():
            app = database.find_app(self.db_file, word.strip("?.!,"))
            if app is not None:
                return f"Application {app['app_id']} is for {app['student_name']} in program {app['program_code']} with intake term {app['intake_term']} and status {app['status']}."
        return f"Application {app_id} not found."

    def look_up_program(self, program_code):
        """Look up a program by code.

        Args:
            program_code: A program code string, e.g. SWT_129
        """
        for word in program_code.upper().split():
            program = database.find_program(self.db_file, word.strip("?.!,"))
            if program is not None:
                return (
                    f"Program {program['program_code']} is {program['program_name']},"
                    f"with application {program['app_type']},"
                    f"with intake term {program['intake_term']},"
                    f"level {program['program_level']},"
                    f"and with status {program['status']},"
                )
        return f"Program {program_code} not found."

    def request_change_of_term(self, app_id, new_term):
        """Request a change of intake term for an application.

        Args:
            app_id: An application ID string, e.g. A100
            new_term: A new intake term string, e.g. Fall
        """
        app_id = app_id.upper()
        new_term = new_term.strip().capitalize()
        app = database.find_app(self.db_file, app_id)
        if app is None:
            return f"Application {app_id} not found."
        if app["intake_term"] == new_term:
            return f"Application {app_id} already has intake term {new_term}."

        number = database.add_change_request(self.db_file, app_id, new_term)
        return f"Change request {number} for application {app_id} to change intake term to {new_term} has been submitted."

    def check_request(self, number):
        """Check the status of a change request.

        Args:
            number: A change request number, e.g. 1
        """
        request = database.find_request(self.db_file, number)
        if request is None:
            return f"Request {number} does not exist."
        return f"Request {number} for application {request['app_id']} to change intake term to {request['new_term']} is currently {request['status']}."

    def run(self, name, arguments, history):
        """Check arguments against customer messages before using a tool."""
        if name == "look_up_app":
            app_id = self.clean(arguments, "app_id")
            if not app_id:
                return "The application ID is missing. Ask the customer for it."
            if not self.customer_said(history, app_id):
                return "The customer has not given app ID. Ask them for it."
            return self.look_up_app(app_id)

        if name == "look_up_program":
            program_code = self.clean(arguments, "program_code")
            if not program_code:
                return "The program code is missing, ask the customer for it"
            return self.look_up_program(program_code)

        if name == "request_change_of_term":
            app_id = self.clean(arguments, "app_id")
            new_term = self.clean(arguments, "new_term")
            if not app_id or not new_term:
                return "The application ID or new intake term is missing. Ask the customer for it."
            if not self.customer_said(history, app_id):
                return "The customer has not given app ID. Ask them for it."
            if not self.customer_said(history, new_term):
                return "The customer has not given that intake term. Ask them for it."

            return self.request_change_of_term(app_id, new_term)

        if name == "check_request":
            number = self.clean(arguments, "number")
            if not number:
                return "The request number is missing. Ask the customer for it."
            if not self.customer_said(history, number):
                return "The customer has not given request number. Ask them for it."
            return self.check_request(number)

        return (
            f"Tool {name} is not available. Ask the customer for a different request."
        )

    def clean(self, arguments, key):
        """Return one argument as text without extra spaces, or "" if it is missing."""
        return str(arguments.get(key, "")).strip()

    def words(self, text):
        """Return text in lower case as whole words, without ?.!,# around each word."""
        cleaned = []
        for word in text.lower().split():
            cleaned.append(word.strip("?.!,#"))
        return " " + " ".join(cleaned) + " "

    def customer_said(self, history, text):
        """Return True if the customer typed text as whole words."""
        wanted = self.words(text)
        for message in history:
            if message["role"] == "user" and wanted in self.words(message["content"]):
                return True
        return False
