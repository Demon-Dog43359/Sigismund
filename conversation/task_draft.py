class TaskDraft:
    def __init__(self):
        self.action=None

        self.title=None
        self.description=None
        self.list = 'incoming_orders'

        self.current_title = None
        self.new_title = None
        self.new_description = None

    def is_complete(self):
        return self.action is not None

    def show(self):
        return {
            "Action": self.action,
            "Title": self.title,
            "Description": self.description,
            "List": self.list,
            "Current Title": self.current_title,
            "New Title": self.new_title,
            "New Description": self.new_description
        }
