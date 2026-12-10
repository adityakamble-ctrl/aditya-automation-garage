# ============================================
# ASSIGNMENT 7: ERROR HANDLING & ASSERTIONS
# ============================================
#
# Goal: Learn how Python reports problems (exceptions), how to handle
# them with try / except, and how tests use assert to check results.
# Assertions are exactly how pytest decides whether a test passed or failed.
#
# Instructions:
# - Replace each TODO with your own code.
# - Run the file (python assignment_7_errors_and_assertions.py)
#   and compare your output with the "Expected" comments.
# - Some TODOs ask you to cause an error on purpose. Always wrap those in
#   try / except so the rest of the file keeps running.


# ---- PART A: Reading errors ----
# Each kind of problem has a name: ValueError, ZeroDivisionError,
# KeyError, IndexError, TypeError ...

# TODO: Wrap each line below in its own try / except. In each except,
# print the name of the error, like this:
#   except ZeroDivisionError:
#       print("ZeroDivisionError caught")
#
#   int("fifty")
#   10 / 0
#   [1, 2, 3][5]
#   {"login": 0}["checkout"]
#
# Expected:
#   ValueError caught
#   ZeroDivisionError caught
#   IndexError caught
#   KeyError caught


# ---- PART B: try / except / else / finally ----

# TODO: Write a function safe_pass_rate(passed, total) that:
#   - returns the pass percentage rounded to 1 decimal place
#   - returns 0.0 and prints "No tests were run" if total is 0
#     (catch the ZeroDivisionError instead of checking with if)
# Print the result for (46, 50) and (0, 0).
#
# Expected:
#   92.0
#   No tests were run
#   0.0


# TODO: Test data often arrives as text. Loop over raw_counts, convert
# each value to int and add it to a total. If a value can't be converted,
# print a warning and skip it. Use "finally" to print "Checked: <value>"
# for every value.

raw_counts = ["12", "8", "N/A", "5"]

# Expected:
#   Checked: 12
#   Checked: 8
#   Skipping bad value: N/A
#   Checked: N/A
#   Checked: 5
#   Total: 25


# ---- PART C: assert ----
# assert condition, "message"
# If the condition is True, nothing happens. If it is False, Python
# raises an AssertionError with your message.

# TODO: Write these three asserts. They should all pass silently.
# After them, print "All checks passed".
#   - status code 200 equals 200
#   - "Welcome" is in the text "Welcome back, Aditya"
#   - a response time of 850 ms is under 1000 ms
#
# Expected:
#   All checks passed


# TODO: Now write an assert that FAILS on purpose:
#   expected_title = "Dashboard"
#   actual_title = "Login"
#   assert actual_title == expected_title, f"Expected '{expected_title}' but got '{actual_title}'"
# Wrap it in try / except AssertionError as e: and print the message.
#
# Expected:
#   Test failed: Expected 'Dashboard' but got 'Login'


# ---- PART D: A mini test runner ----
# This is a tiny version of what pytest does for you.

def test_login_title():
    assert "Login" == "Login", "Title mismatch"

def test_cart_total():
    assert 100 + 50 == 160, "Cart total should be 150"

def test_user_count():
    users = ["aditya", "swaraj", "anita"]
    assert len(users) == 3, "Expected 3 users"

# TODO: Put the three test functions above in a list (no brackets after
# the names, e.g. tests = [test_login_title, ...]).
# Loop over the list, call each test inside try / except AssertionError,
# and print PASS or FAIL with the function's name (use test.__name__).
# Count the passes and failures and print a summary at the end.
#
# Expected:
#   PASS: test_login_title
#   FAIL: test_cart_total -> Cart total should be 150
#   PASS: test_user_count
#   2 passed, 1 failed


# ---- BONUS ----
# TODO: Raise your own error. Write a function set_priority(level) that
# raises ValueError("Priority must be P0, P1, P2 or P3") if level is not
# one of those, and otherwise returns f"Priority set to {level}".
# Call it with "P1" and with "P9" (catch the error and print its message).
#
# Expected:
#   Priority set to P1
#   Error: Priority must be P0, P1, P2 or P3
#
# In one line, when would you use assert and when would you use
# try / except?
#
# Your explanation:
