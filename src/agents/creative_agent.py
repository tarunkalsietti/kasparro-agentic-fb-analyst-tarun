class CreativeAgent:
    def generate(self, df, threshold=0.8):
        low_ctr = df[df["ctr"] < threshold]

        creatives = []
        for _, row in low_ctr.iterrows():
            creatives.append({
                "old_message": row["creative_message"],
                "new_headline": f"Upgrade Your Style with {row['creative_type']}!",
                "new_message": f"Discover comfort and quality like never before. Try our premium {row['creative_type']} today!",
                "cta": "Shop Now"
            })
        return creatives
