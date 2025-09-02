import argparse
import json
import os
import sys

IDEAS_FILE = "grantworthy_ideas.json"

class AutomationCLI:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="Business Idea Automation CLI")
        subparsers = self.parser.add_subparsers(dest="command", help="Command to execute")

        run_parser = subparsers.add_parser("run", help="Run automated business idea generation and testing")
        run_parser.add_argument("--count", type=int, default=1000, help="Number of ideas to generate and test")

        list_parser = subparsers.add_parser("list", help="List grantworthy business ideas")
        list_parser.add_argument("--limit", type=int, default=10, help="Number of ideas to show")

        export_parser = subparsers.add_parser("export", help="Export grantworthy ideas to a file")
        export_parser.add_argument("--output", type=str, default="exported_ideas.json", help="Output file name")

    def run(self):
        args = self.parser.parse_args()
        if args.command == "run":
            self.run_automation(args.count)
        elif args.command == "list":
            self.list_ideas(args.limit)
        elif args.command == "export":
            self.export_ideas(args.output)
        else:
            self.parser.print_help()

    def run_automation(self, count):
        import random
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
        keywords = ["AI", "solar", "mental health", "recycled", "remote learning", "vertical", "accessible"]
        grantworthy_ideas = []
        for _ in range(count):
            idx = random.randint(0, len(ideas)-1)
            idea = ideas[idx]
            if idea["type"] == "common":
                startup_cost = random.randint(10000, 75000)
                predicted_revenue = random.randint(startup_cost + 5000, 150000)
            else:
                startup_cost = random.randint(30000, 200000)
                predicted_revenue = random.randint(startup_cost + 10000, 500000)
            grant_potential = any(kw.lower() in idea["title"].lower() or kw.lower() in idea["body"].lower() for kw in keywords)
            if grant_potential:
                grantworthy_ideas.append({
                    "title": idea["title"],
                    "body": idea["body"],
                    "predicted_revenue": predicted_revenue,
                    "startup_cost": startup_cost
                })
        with open(IDEAS_FILE, "w") as f:
            json.dump(grantworthy_ideas, f, indent=2)
        print(f"Generated and logged {len(grantworthy_ideas)} grantworthy ideas.")

    def list_ideas(self, limit):
        if not os.path.exists(IDEAS_FILE):
            print("No grantworthy ideas found. Run automation first.")
            return
        with open(IDEAS_FILE, "r") as f:
            ideas = json.load(f)
        for i, idea in enumerate(ideas[:limit]):
            print(f"[{i+1}] {idea['title']}\n   {idea['body']}\n   Revenue: ${idea['predicted_revenue']} | Startup Cost: ${idea['startup_cost']}\n")

    def export_ideas(self, output):
        if not os.path.exists(IDEAS_FILE):
            print("No grantworthy ideas found. Run automation first.")
            return
        with open(IDEAS_FILE, "r") as f:
            ideas = json.load(f)
        with open(output, "w") as out:
            json.dump(ideas, out, indent=2)
        print(f"Exported {len(ideas)} ideas to {output}.")

if __name__ == "__main__":
    cli = AutomationCLI()
    cli.run()
