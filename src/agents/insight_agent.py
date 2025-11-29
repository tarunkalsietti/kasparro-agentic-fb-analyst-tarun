class InsightAgent:
    def generate(self, summary):
        return [
            {
                "hypothesis": "ROAS may have dropped due to creative fatigue.",
                "reasoning": "Top creatives repeated many times.",
            },
            {
                "hypothesis": "Low CTR campaigns caused poor conversions.",
                "reasoning": "Mean CTR below benchmark in summary.",
            }
        ]
