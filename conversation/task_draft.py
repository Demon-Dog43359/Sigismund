class TaskDraft:
    def __init__(self):
        self.title=None
        self.description=None
        self.list = 'incoming_orders'

    def is_complete(self):
        return self.title is not None

    def show(self):
        return {
            "Title": self.title,
            "Description": self.description,
            "List": self.list
        }
