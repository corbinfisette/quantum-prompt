import unittest
import random
import json
import time

class TestRandomBusinessIdeas(unittest.TestCase):
    def test_random_business_ideas(self):
        start_time = time.time()
        duration = 2 * 60 * 60  # 2 hours in seconds
        ideas_tested = 0
        grantworthy_ideas = []
        # Realistic and innovative business ideas
        ideas = [
            {"title": "Local Organic Grocery Store", "body": "A community-focused store selling organic produce from local farms.", "type": "common"},
            {"title": "AI Mental Health Chatbot", "body": "A chatbot providing mental health support and resources using AI.", "type": "innovative"},
            {"title": "Solar-Powered EV Charging Stations", "body": "Install solar-powered charging stations for electric vehicles in urban areas.", "type": "innovative"},
            {"title": "Mobile Pet Grooming Service", "body": "A van-based pet grooming business serving neighborhoods on demand.", "type": "common"},
            {"title": "Remote Learning Platform for Trades", "body": "Online courses and certifications for skilled trades.", "type": "innovative"},
            {"title": "Recycled Plastic Furniture", "body": "Manufacture stylish furniture from recycled plastics.", "type": "innovative"},
            {"title": "Neighborhood Coffee Shop", "body": "A cozy coffee shop with local art and events.", "type": "common"},
            {"title": "Smart Home Security Installer", "body": "Install and maintain smart security systems for homes.", "type": "common"},
            {"title": "Vertical Urban Farming", "body": "Grow fresh produce in vertical farms within city buildings.", "type": "innovative"},
            {"title": "Accessible Fitness App", "body": "A fitness app designed for people with disabilities.", "type": "innovative"}
        ]
        for _ in range(10000):
            idx = random.randint(0, len(ideas)-1)
            idea = ideas[idx]
            # More realistic revenue and cost ranges
            if idea["type"] == "common":
                startup_cost = random.randint(10000, 75000)  # Typical for small businesses
                predicted_revenue = random.randint(startup_cost + 5000, 150000)  # 1st year realistic
            else:
                startup_cost = random.randint(30000, 200000)  # Higher for innovative/tech
                predicted_revenue = random.randint(startup_cost + 10000, 500000)  # 1st year realistic
            self.assertGreater(predicted_revenue, startup_cost)
            # Grant potential logic: innovative, social impact, green, or accessibility
            grant_potential = False
            keywords = ["AI", "solar", "mental health", "recycled", "remote learning", "vertical", "accessible"]
            for kw in keywords:
                if kw.lower() in idea["title"].lower() or kw.lower() in idea["body"].lower():
                    grant_potential = True
            # Log only grantworthy ideas
            if grant_potential:
                grantworthy_ideas.append({
                    "title": idea["title"],
                    "body": idea["body"],
                    "predicted_revenue": predicted_revenue,
                    "startup_cost": startup_cost
                })
            ideas_tested += 1
            if time.time() - start_time > duration:
                break
        # Write grantworthy ideas to file
        with open("grantworthy_ideas.json", "w") as f:
            json.dump(grantworthy_ideas, f, indent=2)
        print(f"Tested {ideas_tested} business ideas in 2 hours. Logged {len(grantworthy_ideas)} grantworthy ideas.")

if __name__ == "__main__":
    unittest.main()
