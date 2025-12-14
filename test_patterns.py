import unittest
import re

class TestPatternRecognition(unittest.TestCase):
    
    def test_email_pattern(self):
        # The pattern from the main script
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        
        valid_emails = [
            "test@example.com",
            "user.name@domain.co.uk",
            "first+last@gmail.com"
        ]
        invalid_emails = [
            "testexample.com",
            "user@domain",
            "@domain.com"
        ]
        
        for email in valid_emails:
            self.assertIsNotNone(re.search(pattern, email), f"Should match valid email: {email}")
            
        for email in invalid_emails:
            self.assertIsNone(re.search(pattern, email), f"Should not match invalid email: {email}")

    def test_phone_pattern(self):
        # The pattern from the main script
        pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        
        valid_phones = [
            "123-456-7890",
            "(123) 456 7890",
            "123 456 7890",
            "123.456.7890"
        ]
        
        for phone in valid_phones:
            self.assertIsNotNone(re.search(pattern, phone), f"Should match valid phone: {phone}")

    def test_date_pattern(self):
        # The pattern from the main script
        pattern = r'\b(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/\d{4}\b'
        
        valid_dates = [
            "01/01/2025",
            "31/12/1999",
            "15/05/2024"
        ]
        invalid_dates = [
            "1/1/2025",   # Needs padding per current regex
            "32/01/2025", # Invalid day
            "15/13/2025"  # Invalid month
        ]
        
        for date in valid_dates:
            self.assertIsNotNone(re.search(pattern, date), f"Should match valid date: {date}")
            
        for date in invalid_dates:
            self.assertIsNone(re.search(pattern, date), f"Should not match invalid date: {date}")

if __name__ == '__main__':
    unittest.main()
