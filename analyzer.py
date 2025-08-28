class FeedbackAnalyzer:
    def analyze_feedback(self, feedback_data):
        # Analyze the collected feedback data to identify trends and insights
        analysis_results = {
            "positive": 0,
            "negative": 0,
            "neutral": 0,
            "total": len(feedback_data)
        }
        
        for feedback in feedback_data:
            if feedback['rating'] > 3:
                analysis_results["positive"] += 1
            elif feedback['rating'] < 3:
                analysis_results["negative"] += 1
            else:
                analysis_results["neutral"] += 1
        
        return analysis_results

    def generate_report(self, analysis_results):
        # Generate a report based on the analysis results
        report = (
            f"Feedback Analysis Report:\n"
            f"Total Feedback: {analysis_results['total']}\n"
            f"Positive Feedback: {analysis_results['positive']}\n"
            f"Negative Feedback: {analysis_results['negative']}\n"
            f"Neutral Feedback: {analysis_results['neutral']}\n"
        )
        return report