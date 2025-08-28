class FeedbackCollector:
    def __init__(self, storage_backend):
        self.storage_backend = storage_backend

    def collect_feedback(self, response):
        feedback = input(f"Please provide your feedback for the following response:\n{response}\n")
        return feedback

    def store_feedback(self, feedback):
        self.storage_backend.save(feedback)