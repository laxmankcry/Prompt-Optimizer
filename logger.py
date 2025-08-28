class Logger:
    def __init__(self, log_file='application.log'):
        self.log_file = log_file

    def log_event(self, event):
        with open(self.log_file, 'a') as f:
            f.write(f"EVENT: {event}\n")

    def log_error(self, error):
        with open(self.log_file, 'a') as f:
            f.write(f"ERROR: {error}\n")