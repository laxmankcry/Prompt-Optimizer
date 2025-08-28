class PerformanceTracker:
    def __init__(self):
        self.metrics = {}

    def track_performance(self, metrics):
        for key, value in metrics.items():
            if key in self.metrics:
                self.metrics[key].append(value)
            else:
                self.metrics[key] = [value]

    def generate_performance_report(self):
        report = "Performance Report:\n"
        for key, values in self.metrics.items():
            report += f"{key}: {sum(values) / len(values):.2f} (Average)\n"
        return report.strip()