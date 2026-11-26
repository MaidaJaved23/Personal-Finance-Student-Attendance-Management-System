"""
Basic & Easy Unit Tests for Attendance Cleaner and Expense Tracker
Run with:  python -m unittest test_project.py
"""

import os
import tempfile
import unittest
from unittest.mock import patch

import attendance_cleaner
import expense_tracker


class TestAttendanceCleaner(unittest.TestCase):
    # Test 1: Extra spaces aur lowercase/uppercase fix hona chahiye
    def test_clean_spaces_and_capitalization(self):
        raw_lines = ["  ali   khan  \n", "SARA AHMED\n"]
        result = attendance_cleaner.clean_names(raw_lines)
        self.assertEqual(result, ["Ali Khan", "Sara Ahmed"])

    # Test 2: Duplicate names remove aur A-Z sort hona chahiye
    def test_remove_duplicates_and_sort(self):
        raw_lines = ["Zain Malik", "ali khan", "ALI KHAN", "Bilal Hussain"]
        result = attendance_cleaner.clean_names(raw_lines)
        self.assertEqual(result, ["Ali Khan", "Bilal Hussain", "Zain Malik"])

    # Test 3: Blank lines aur 'name' header skip hona chahiye
    def test_skip_blank_lines_and_header(self):
        raw_lines = ["name\n", "   \n", "Fatima Noor\n"]
        result = attendance_cleaner.clean_names(raw_lines)
        self.assertEqual(result, ["Fatima Noor"])


class TestExpenseTracker(unittest.TestCase):
    # Test 4: Save aur Load CSV sahi kaam karna chahiye
    def test_save_and_load_expenses(self):
        sample = [
            {"date": "2026-11-10", "item": "Lunch, burger", "category": "Food", "amount": 250.50}
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = os.path.join(tmpdir, "test_expenses.csv")
            saved = expense_tracker.save_expenses(sample, file_name=csv_path)
            loaded = expense_tracker.load_expenses(file_name=csv_path)

            self.assertTrue(saved)
            self.assertEqual(loaded, sample)

    # Test 5: Unique categories sahi nikalni chahiye
    def test_unique_categories(self):
        sample = [
            {"date": "2026-11-10", "item": "Burger", "category": "Food", "amount": 200.0},
            {"date": "2026-11-11", "item": "Pizza", "category": "Food", "amount": 300.0},
            {"date": "2026-11-12", "item": "Book", "category": "Study", "amount": 150.0},
        ]
        categories = expense_tracker.unique_categories(sample)
        self.assertEqual(categories, {"Food", "Study"})

    # Test 6: Agar CSV save fail ho jaye, to list mein naya expense add nahi hona chahiye
    @patch("expense_tracker.save_expenses", return_value=False)
    @patch("builtins.input", side_effect=["2026-11-15", "Coffee", "Food", "120"])
    def test_unsaved_expense_not_added_to_list(self, mock_input, mock_save):
        expenses = [
            {"date": "2026-11-10", "item": "Burger", "category": "Food", "amount": 200.0}
        ]
        expense_tracker.add_expense(expenses)

        # List ki length 1 hi rehni chahiye (unsaved item add nahi hua)
        self.assertEqual(len(expenses), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
