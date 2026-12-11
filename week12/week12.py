# # 1) Combine two lists
# def combine_both(list1, list2):
#     return list1 + list2
#
#
# # 2) Find elements that appear in both lists
# def check_for_both(list_a, list_b):
#     return [item for item in list_a if item in list_b]
#
#
# # 3) Check whether a list is a palindrome
# def is_palindrome_list(lst):
#     return lst == lst[::-1]
#
#
# # 4) Return the second-largest distinct number
# def second_largest(lst):
#     unique_numbers = set(lst)
#
#     if len(unique_numbers) < 2:
#         raise ValueError("The list must contain at least two distinct numbers.")
#
#     largest = max(unique_numbers)
#     unique_numbers.remove(largest)
#     return max(unique_numbers)
#
#
# # 5) Return numbers between 10 and 50, inclusive
# def filter_range(lst):
#     return [number for number in lst if 10 <= number <= 50]
#
#
# # Combine characters from two strings alternately
# def conjunction(str1, str2):
#     result = []
#
#     for i in range(max(len(str1), len(str2))):
#         if i < len(str1):
#             result.append(str1[i])
#         if i < len(str2):
#             result.append(str2[i])
#
#     return "".join(result)
#
#
# # Calculate a number's factorial
# def factorial(n):
#     if n < 0:
#         raise ValueError("Factorial is not defined for negative numbers.")
#
#     result = 1
#     for number in range(1, n + 1):
#         result *= number
#
#     return result
#
#
# # Check whether a number is an Armstrong number
# def is_armstrong(n):
#     if n < 0:
#         return False
#
#     digits = str(n)
#     power = len(digits)
#     total = sum(int(digit) ** power for digit in digits)
#
#     return total == n
#
#
# # Enter scores until -1 is entered
# def calculate_scores():
#     total = 0
#     count = 0
#     passed = 0
#     failed = 0
#
#     while True:
#         try:
#             score = int(input("Enter a score (-1 to finish): "))
#         except ValueError:
#             print("Please enter a valid integer.")
#             continue
#
#         if score == -1:
#             break
#
#         if score < 0:
#             print("Negative scores are not accepted.")
#             continue
#
#         total += score
#         count += 1
#
#         if score >= 60:
#             passed += 1
#         else:
#             failed += 1
#
#     if count == 0:
#         print("No scores were entered.")
#     else:
#         print(f"Average: {total / count:.2f}")
#         print(f"Passed: {passed}")
#         print(f"Failed: {failed}")
#
#
# # Example calls
# if __name__ == "__main__":
#     list1 = [1, 2, 3, 4]
#     list2 = ["Red", "Green", "Black"]
#     print("Combined lists:", combine_both(list1, list2))
#
#     list_a = [1, 2, 3, 4, 5]
#     list_b = [3, 4, 5, 6, 7]
#     print("Common elements:", check_for_both(list_a, list_b))
#
#     print("Is palindrome:", is_palindrome_list([1, 2, 3, 2, 1]))
#
#     print("Second largest:", second_largest([10, 3, 8, 10, 2]))
#     print("Numbers from 10 to 50:", filter_range([15, 9, 10, 50, 49, 51]))
#
#     print("Combined strings:", conjunction("ABC", "123"))
#     print("Factorial of 5:", factorial(5))
#     print("Is 153 an Armstrong number?", is_armstrong(153))
#
#     calculate_scores()