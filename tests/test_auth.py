from seleniumbase import BaseCase
import pytest
import string
import random

def random_string(length=8):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

class AuthTest(BaseCase):
    
    def test_auth_flow(self):
        # Configuration
        base_url = "http://127.0.0.1:5000"
        test_email = f"testuser_{random_string()}@example.com"
        test_password = "password123"
        test_name = "Test User"
        
        # 1. Test Homepage Access
        self.open(base_url)
        self.assert_text("Welcome", "h1")
        
        # 2. Test Registration Flow
        self.click('a[href="/register"]')
        self.assert_text("Register", "h2")
        
        # Fill in registration form
        self.type('input[name="name"]', test_name)
        self.type('input[name="email"]', test_email)
        self.type('input[name="password"]', test_password)
        self.click('button[type="submit"]')
        
        # Should redirect to login
        self.assert_text("Login", "h2")
        
        # 3. Test Login Flow
        self.type('input[name="email"]', test_email)
        self.type('input[name="password"]', test_password)
        self.click('button[type="submit"]')
        
        # Should redirect to home, and show logout/users links
        self.assert_text("Welcome", "h1")
        self.assert_element('a[href="/logout"]')
        
        # 4. Test Users Page
        self.click('a[href="/users"]')
        self.assert_text("Registered Users", "h2")
        self.assert_text(test_email)
        
        # 5. Test Logout Flow
        self.click('a[href="/logout"]')
        self.assert_text("Welcome", "h1")
        # Ensure logout link is gone, meaning user is logged out
        self.assert_element_absent('a[href="/logout"]')
