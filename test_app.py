import unittest
from unittest.mock import patch
from app import app

class DashBoardRouteTests(unittest.TestCase):
    def test_home_page_display_local_ip(self):
        with patch("app.get_local_ip", return_value = "192.0.1.10"):
            response = app.test_client().get("/")

            self.assertEqual(response.status_code, 200)
            self.assertIn(b"192.0.1.10", response.data)

    if __name__ =="__main__":
        unittest.main()