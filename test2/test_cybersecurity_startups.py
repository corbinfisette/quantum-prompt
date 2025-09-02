import unittest

class TestCybersecurityStartupPredictions(unittest.TestCase):
    def test_healthcare_data_shield(self):
        """
        Startup: Healthcare Data Shield
        Description: Specializes in protecting healthcare data from breaches and ransomware attacks. Offers compliance consulting and real-time monitoring.
        Predicted Revenue: $2,500,000/year
        Startup Cost: $150,000
        """
        predicted_revenue = 2500000
        startup_cost = 150000
        self.assertGreaterEqual(predicted_revenue, 1000000)
        self.assertLessEqual(startup_cost, 200000)

    def test_smb_guardian(self):
        """
        Startup: SMB Guardian
        Description: Provides affordable managed security services for small and medium businesses, including endpoint protection and phishing prevention.
        Predicted Revenue: $1,200,000/year
        Startup Cost: $80,000
        """
        predicted_revenue = 1200000
        startup_cost = 80000
        self.assertGreaterEqual(predicted_revenue, 500000)
        self.assertLessEqual(startup_cost, 100000)

    def test_cloud_lock_ai(self):
        """
        Startup: Cloud Lock AI
        Description: Uses AI to monitor and secure cloud infrastructure for tech startups, automating threat detection and compliance reporting.
        Predicted Revenue: $3,800,000/year
        Startup Cost: $250,000
        """
        predicted_revenue = 3800000
        startup_cost = 250000
        self.assertGreaterEqual(predicted_revenue, 2000000)
        self.assertLessEqual(startup_cost, 300000)

if __name__ == "__main__":
    unittest.main()
