# ============================================
# ASSIGNMENT 4: LOOPS (for / while)
# ============================================



test_cases = ["login", "logout", "search", "checkout", "profile"]

for test_case in test_cases:
    print("Running:", test_case)

results = ["pass", "fail", "pass", "pass", "fail", "fail", "pass", "pass", "blocker", "pass", "skip"]

passed_count = 0
failed_count = 0
blocked_count = 0
skiped_count = 0

for result in results:
    if result == "pass":
        passed_count += 1
    elif result == "fail":
        failed_count += 1
    elif result == "blocker":
        blocked_count += 1
    elif result == "skip":
        skiped_count += 1    

print("Passed:", passed_count, "Failed:", failed_count, "Blocker:", blocked_count, "Skiped:", skiped_count)

for run_number in range(1, 6):
    print("Test run =", run_number)



max_retries = 4
attempt = 1
test_passed = False

while attempt <= max_retries and test_passed is False:
    print("Attempt", attempt)

    if attempt == 5:
        test_passed = True

    attempt += 1

if test_passed:
    print("Test passed after retries.")
else:
    print("Test failed after all retries.")

         








#
# In one line, when would you pick a while loop over a for loop?
#
# Your explanation:


# Review (Swati): Parts A to D work, and I like that you experimented beyond
# the task: counting "blocker" and "skip" in Part B shows you're thinking
# about real test statuses, and in Part D you tried the "change the pass
# condition" variation (max_retries = 4, attempt == 5). The loop correctly
# stops after 4 attempts with "Test failed after all retries." Your
# while condition also correctly includes "test_passed is False", so the
# loop would stop early on a pass.
#
# Small fixes:
# - Part C: the expected format was "Test run #1". Yours prints
#   "Test run = 1". Use an f-string: print(f"Test run #{run_number}")
# - Typo: skiped_count / "Skiped" -> skipped_count / "Skipped".
# - Part D: "while ... and not test_passed" is the more common way to write
#   "test_passed is False".
# - Part B: an item that doesn't match any elif (e.g. "Pass" with a capital
#   P) is silently ignored. Consider an else that counts or prints unknown
#   statuses. Catching unexpected values like this is a tester's job.
#
# Missing:
# - BONUS: the loop that uses break to find the first "fail" isn't there
#   (expected: First failure at test 2), and the while vs for explanation
#   is empty.
