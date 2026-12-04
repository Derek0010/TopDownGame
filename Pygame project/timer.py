

class Timer:
    def __init__(self):
        self.current_time = 0
        self.running = False

    def return_current_time(self):
        return self.current_time

    def is_running(self):
        return self.running

    def set_timer(self, time_set):
        self.current_time = time_set
        self.running = True

    def is_up(self):
        if self.current_time <= 0:
            self.current_time = 0
            self.running = False
            return True
        return False

    def update(self):
        if self.running:
            self.current_time -= 1
        