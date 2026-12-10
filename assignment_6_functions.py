# ============================================
# ASSIGNMENT 6: FUNCTIONS
# ============================================
#
# Goal: Wrap repeated checks into reusable functions, the building
# blocks of every automation framework (one function = one check or
# one helper you can call from many tests).
#
# Instructions:
# - Replace each TODO with your own code.
# - Run the file (python assignment_6_functions.py)
#   and compare your output with the "Expected" comments.
# - Keep each part in order, under its own heading, so it's easy to review.


# ---- PART A: Defining and calling a function ----
# def name(parameters):
#     body (indented)

# TODO: Write a function print_banner() that takes no parameters and
# prints the line below. Call it twice.
#
# Expected:
#   ===== Test Run Started =====
#   ===== Test Run Started =====


# ---- PART B: Parameters and return values ----
# A function can take inputs (parameters) and give back a result (return).

# TODO: Write a function pass_percentage(passed, total) that RETURNS
# the pass percentage rounded to 1 decimal place.
# Hint: round(value, 1)
# Call it and print the result for (46, 50) and (17, 20).
#
# Expected:
#   92.0
#   85.0


# TODO: Write a function check_equal(expected, actual) that returns
# "PASS" if they are equal, otherwise
# "FAIL: expected <expected> but got <actual>".
# Print the result of these three calls:
#   check_equal(200, 200)
#   check_equal("Login", "Log in")
#   check_equal(True, False)
#
# Expected:
#   PASS
#   FAIL: expected Login but got Log in
#   FAIL: expected True but got False


# ---- PART C: Default parameter values ----

# TODO: Write a function is_response_fast(response_ms, limit_ms=1000)
# that returns True if response_ms is less than or equal to limit_ms.
# Print the result of:
#   is_response_fast(850)
#   is_response_fast(1200)
#   is_response_fast(1200, limit_ms=1500)
#
# Expected:
#   True
#   False
#   True


# ---- PART D: Functions working with lists and dictionaries ----

results = ["pass", "fail", "pass", "skip", "pass", "fail"]

# TODO: Write a function count_status(results, status) that returns how
# many times status appears in the results list (use a loop, not .count()).
# Print the counts for "pass", "fail" and "blocked".
#
# Expected:
#   pass: 3
#   fail: 2
#   blocked: 0


test_run = {"tester": "Aditya", "build": "v2.4", "total": 50, "passed": 46}

# TODO: Write a function build_report(run) that takes a dictionary like
# test_run and RETURNS (not prints) a one-line summary string. Use your
# pass_percentage() function from Part B inside it. Print the result.
#
# Expected:
#   Build v2.4 | Tester: Aditya | 46/50 passed (92.0%)


# ---- BONUS ----
# TODO: Write a function validate_email(email) that returns True only if:
#   - the email contains exactly one "@"   (hint: email.count("@"))
#   - there is at least one "." after the "@"
#   - there are no spaces
# Loop over the list below and print each email with its result.

emails = ["aditya@miko.ai", "aditya.miko.ai", "adi@@miko.ai", "adi @miko.ai", "adi@miko"]

# Expected:
#   aditya@miko.ai -> True
#   aditya.miko.ai -> False
#   adi@@miko.ai -> False
#   adi @miko.ai -> False
#   adi@miko -> False
#
# In one line, what is the difference between print() and return
# inside a function?
#
# Your explanation:
