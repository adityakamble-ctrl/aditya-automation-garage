test_cases = ["login", "logout", "search"]

test_cases.append("checkout")
test_cases.append("payment")
print(test_cases)

print("Total test cases:", len(test_cases))

print("First:", test_cases[0])
print("Last:", test_cases[-1])

if "refund" in test_cases:
    print("refund is covered.")
else:
    print("refund is not covered yet.")

    test_run = {
    "tester": "Aditya",
    "total": 50,
    "passed": 46,
    "failed": 4
}
print(test_run["tester"])
print(test_run["passed"])

bug_counts = {
    "login": 0,
    "search": 2,
    "checkout": 5,
    "profile": 1
}

highest_count = -1
most_bugs_module = ""

for module, count in bug_counts.items():
    if count > highest_count:
        highest_count = count
        most_bugs_module = module
print(f"Most bugs: {most_bugs_module} ({highest_count})")

for module, count in bug_counts.items():
    print(module, count)

    total_bugs = 0

for module, count in bug_counts.items():
    print(f"{module}: {count} bug(s)")
    total_bugs += count

print("Total bugs:", total_bugs)

results = ["pass", "fail", "pass", "skip", "pass", "fail", "blocked"]

summary = {}

for status in results:
    if status in summary:
        summary[status] += 1
    else:
        summary[status] = 1
print(summary)

results.append("blocked")

summary = {}

for status in results:
    if status in summary:
        summary[status] += 1
    else:
        summary[status] = 1

print("Updated summary:", summary)


highest_count = -1
most_bugs_module = ""

for module, count in bug_counts.items():
    if count > highest_count:
        highest_count = count
        most_bugs_module = module

print(f"Most bugs: {most_bugs_module} ({highest_count})")


# Your explanation:
# I would use a dictionary when I want to store data
# as key-value pairs and access values using their keys.


# Review (Swati): Part A is correct (append, len, first/last items, and
# the "in" check). Part C's total (8 bugs) and the BONUS "Most bugs:
# checkout (5)" are also correct. But there are two real bugs to fix:
#
# 1. BUG (indentation): the test_run = {...} dictionary is indented under
#    the else: of the "refund" check, so it is only created when refund is
#    NOT covered. I tested it: if "refund" is in test_cases, the program
#    crashes with NameError: name 'test_run' is not defined.
#    Fix: move test_run back to the left margin (no indentation).
#    A small indent mistake changes the logic, so always check indentation.
#
# 2. BUG (double counting): "blocked" is already in the results list, and
#    results.append("blocked") adds it a second time, so the updated
#    summary shows 'blocked': 2. The task was to add "blocked" once
#    and see that your loop handles it without changes.
#
# Also to fix:
# - Part B: adding the "build": "v2.3" key and printing the whole
#   dictionary is missing.
# - Part C: "total_bugs = 0" is indented inside the first loop, so it's
#   reset 4 times. It only works by luck. Put it once, before the loop
#   that adds up the bugs. The first loop (print(module, count)) can be
#   removed, since the second one already prints the right format.
# - The "Most bugs" code appears twice. Keep it once, at the BONUS.
# - Please keep the TODO comments and PART headings and write your code
#   under each, in order. That would have made both bugs easier to spot.
#
# Good explanation in the BONUS. One addition: dictionaries are best when
# you look things up by name (module -> bug count), and lists when order
# matters.
