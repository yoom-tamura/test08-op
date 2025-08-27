# test_main.py
import unittest
from main import get_active_users_from_list, get_user_info

class TestUserFunctions(unittest.TestCase):

    def test_get_user_info(self):
        self.assertEqual(get_user_info(1)["name"], "Alice")
        self.assertIsNone(get_user_info(99))

    def test_get_active_users(self):
        user_ids = [1, 2, 3]
        expected_active_users = ["Alice", "Charlie"]
        self.assertEqual(get_active_users_from_list(user_ids), expected_active_users)

if __name__ == '__main__':
    unittest.main()
