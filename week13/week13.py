# import string
#
#
# # 1. Count the letters in a sentence, ignoring uppercase and lowercase
# def check_letter():
#     text = input("Please enter a sentence: ").lower()
#
#     for letter in string.ascii_lowercase:
#         count = text.count(letter)
#         if count > 0:
#             print(letter, count)
#
#
# check_letter()
#
#
# # 2. Add fruit to the inventory or increase its quantity
# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
#
# new_inventory = {}
#
# add_fruit(new_inventory, "apple", 40)
# print(new_inventory["apple"])
#
# add_fruit(new_inventory, "apple", 40)
# print(new_inventory["apple"])
#
# add_fruit(new_inventory, "banana")
# print(new_inventory)
#
#
# # 3. Translate an English sentence into Pirate
# def translator(text):
#     translations = {
#         "sir": "matey",
#         "hotel": "fleabag inn",
#         "student": "swabbie",
#         "boy": "matey",
#         "madam": "proud beauty",
#         "professor": "foul blaggart",
#         "hello": "avast",
#         "students": "swabbies"
#     }
#
#     words = text.split()
#     translated_words = []
#
#     for word in words:
#         translated_words.append(translations.get(word, word))
#
#     return " ".join(translated_words)
#
#
# print(translator("sir you need to get your boy out of the professor room and say hello to our students"))
#
#
# # 4. Calculate and report student grades
# grades = {
#     "Ayşe": [85, 92, 78],
#     "Mehmet": [55, 61, 48],
#     "Zeynep": [90, 88, 95],
#     "Can": [70, 65, 80]
# }
#
#
# def average(scores):
#     if len(scores) == 0:
#         return 0
#
#     total = 0
#     for score in scores:
#         total += score
#
#     return total / len(scores)
#
#
# def get_grade(grade):
#     if grade < 60:
#         return "F"
#     elif grade < 70:
#         return "D"
#     elif grade < 80:
#         return "C"
#     elif grade < 90:
#         return "B"
#     else:
#         return "A"
#
#
# def report_grades(grades):
#     for name in grades:
#         student_average = average(grades[name])
#         print(name, round(student_average, 1), get_grade(student_average))
#
#
# def top_student(grades):
#     if len(grades) == 0:
#         return None
#
#     best = None
#
#     for name in grades:
#         if best is None or average(grades[name]) > average(grades[best]):
#             best = name
#
#     return best
#
#
# report_grades(grades)
# print("Highest Average:", top_student(grades))