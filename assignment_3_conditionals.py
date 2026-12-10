
test_result = "pass"   

if test_result == "pass":
    print("Test passed.")
else:
    print("Test failed.")


pass_percentage = 82.5   

if pass_percentage >= 95:
    build_grade = "Excellent"
elif pass_percentage >= 80:
    build_grade = "Acceptable"
elif pass_percentage >= 60:
    build_grade = "Needs improvement"
else:
    build_grade = "Not release-ready"

print(build_grade)

pass_percentage_2 = 92
critical_bugs = 0

if pass_percentage_2 >= 90 and critical_bugs == 0:
    print("Release approved.")
else:
    print("Release blocked.")


# Review (Swati): All three parts are correct.
# - Part A: if/else on test_result works for both "pass" and "fail".
# - Part B: the elif chain checks the highest grade first (>= 95, >= 80,
#   >= 60, else), so 82.5 correctly gives "Acceptable" without extra
#   "and < 95" checks. That's exactly the right approach.
# - Part C: "pass_percentage_2 >= 90 and critical_bugs == 0" combines both
#   conditions correctly.
#
# Missing:
# - BONUS: the one-line explanation of elif vs multiple separate if
#   statements isn't there. Hint: with separate ifs, 97 would match >= 95
#   AND >= 80 AND >= 60, so build_grade would be overwritten.
# - The TODO comments and PART headings were deleted. Please keep them and
#   write your code under each one.
