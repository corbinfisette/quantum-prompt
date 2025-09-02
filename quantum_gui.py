import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QTextEdit, QPushButton, QComboBox, QMessageBox
)
from PyQt5.QtCore import Qt
import json
import os

class QuantumPromptGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Quantum Prompting System")
        self.setGeometry(100, 100, 500, 400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.title_label = QLabel("Prompt Title:")
        self.title_input = QLineEdit()
        layout.addWidget(self.title_label)
        layout.addWidget(self.title_input)

        self.body_label = QLabel("Prompt Body:")
        self.body_input = QTextEdit()
        layout.addWidget(self.body_label)
        layout.addWidget(self.body_input)

        self.revenue_label = QLabel("Predicted Revenue ($):")
        self.revenue_input = QLineEdit()
        layout.addWidget(self.revenue_label)
        layout.addWidget(self.revenue_input)

        self.cost_label = QLabel("Startup Cost ($):")
        self.cost_input = QLineEdit()
        layout.addWidget(self.cost_label)
        layout.addWidget(self.cost_input)

        self.random_button = QPushButton("🎲 Random Prompt")
        self.random_button.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold; padding: 8px; border-radius: 6px;")
        self.random_button.clicked.connect(self.generate_random_prompt)
        layout.addWidget(self.random_button)

        self.save_button = QPushButton("💾 Save Prompt")
        self.save_button.setStyleSheet("background-color: #2196F3; color: white; font-weight: bold; padding: 8px; border-radius: 6px;")
        self.save_button.clicked.connect(self.save_prompt)
        layout.addWidget(self.save_button)

        self.plan_button = QPushButton("📝 Generate Business Plan")
        self.plan_button.setStyleSheet("background-color: #FF9800; color: white; font-weight: bold; padding: 8px; border-radius: 6px;")
        self.plan_button.clicked.connect(self.generate_business_plan)
        layout.addWidget(self.plan_button)

        self.plan_output = QTextEdit()
        self.plan_output.setReadOnly(True)
        self.plan_output.setStyleSheet("background-color: #fffbe7; font-family: Georgia; font-size: 15px; border: 1px solid #ffe0b2; margin-top: 10px;")
        layout.addWidget(self.plan_output)

        self.status_label = QLabel("")
        self.status_label.setStyleSheet("color: #009688; font-size: 14px; margin-top: 10px;")
        layout.addWidget(self.status_label)

        self.setStyleSheet("background-color: #f5f5f5; font-family: Arial;")
        self.setLayout(layout)

    def generate_business_plan(self):
        title = self.title_input.text().strip()
        body = self.body_input.toPlainText().strip()
        revenue = self.revenue_input.text().strip()
        cost = self.cost_input.text().strip()
        if not title or not body or not revenue or not cost:
            self.plan_output.setText("Please fill in all fields to generate a business plan.")
            return
        plan = f"""
<h2 style='color:#2196F3;'>{title}</h2>
<b>Business Concept:</b> <span style='color:#333;'>{body}</span><br><br>
<b>Market Opportunity:</b> <span style='color:#333;'>This business addresses a growing need for advanced cybersecurity solutions in a rapidly digitizing world.</span><br><br>
<b>Revenue Prediction:</b> <span style='color:green;'>{revenue} per year</span><br>
<b>Startup Cost:</b> <span style='color:red;'>{cost}</span><br><br>
<b>Key Strategies:</b>
<ul>
  <li>Build a strong brand and online presence</li>
  <li>Leverage partnerships and certifications</li>
  <li>Focus on customer trust and recurring contracts</li>
  <li>Scale operations with automation and cloud tools</li>
</ul>
<b>Vision:</b> <span style='color:#333;'>Become a leader in cybersecurity innovation and trusted partner for clients worldwide.</span>
"""
        self.plan_output.setHtml(plan)

    def generate_random_prompt(self):
        import random
        titles = [
            "AI-Powered Phishing Detector",
            "Blockchain Secure Messaging",
            "IoT Device Security Platform",
            "Cloud Compliance Automation",
            "Zero Trust Network Startup",
            "Quantum Encryption Service"
        ]
        bodies = [
            "A service that uses AI to detect and block phishing attempts in real time for businesses.",
            "A messaging app that leverages blockchain for secure, tamper-proof communication.",
            "A platform to monitor and secure IoT devices in smart homes and offices.",
            "Automate cloud compliance checks and reporting for regulated industries.",
            "Implement zero trust security models for remote workforces.",
            "Offer quantum-resistant encryption for sensitive data transfers."
        ]
        revenues = ["$1,200,000", "$2,500,000", "$3,800,000", "$950,000", "$4,200,000", "$1,750,000"]
        costs = ["$80,000", "$150,000", "$250,000", "$60,000", "$300,000", "$120,000"]
        idx = random.randint(0, len(titles)-1)
        self.title_input.setText(titles[idx])
        self.body_input.setText(bodies[idx])
        self.revenue_input.setText(revenues[idx])
        self.cost_input.setText(costs[idx])
        self.status_label.setText("✨ Random business idea generated!")

    def save_prompt(self):
        title = self.title_input.text().strip()
        body = self.body_input.toPlainText().strip()
        revenue = self.revenue_input.text().strip()
        cost = self.cost_input.text().strip()
        if not title or not body or not revenue or not cost:
            QMessageBox.warning(self, "Input Error", "All fields are required.")
            return
        prompt = {
            "title": title,
            "body": body,
            "predicted_revenue": revenue,
            "startup_cost": cost
        }
        file_path = "superposed.json"
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                data = json.load(f)
        else:
            data = {"superposed_prompts": []}
        data["superposed_prompts"].append(prompt)
        with open(file_path, "w") as f:
            json.dump(data, f, indent=2)
        self.status_label.setText(f"✅ Prompt '{title}' saved.")
        self.title_input.clear()
        self.body_input.clear()
        self.revenue_input.clear()
        self.cost_input.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QuantumPromptGUI()
    window.show()
    sys.exit(app.exec_())
