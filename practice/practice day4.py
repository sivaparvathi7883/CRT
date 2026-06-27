# # Day 4 Practice Problems: String Methods, Anagrams, and Recursion


# def problem_1_string_lower():
#     text = "PyThOn"
#     print(text.lower())


# def problem_2_string_upper():
#     text = "hello"
#     print(text.upper())


# def problem_3_string_strip():
#     text = "   data   "
#     print(text.strip())


# def problem_4_string_replace():
#     text = "This is a bad idea"
#     print(text.replace("bad", "good"))


# def problem_5_string_split():
#     text = "apple,banana,cherry"
#     print(text.split(","))


# def problem_6_string_join():
#     items = ["A", "B", "C"]
#     print("-".join(items))


# def problem_7_string_find():
#     text = "The quick brown fox"
#     print(text.find("fox"))


# def problem_8_string_count():
#     text = "apple"
#     print(text.count("p"))


# def problem_9_is_digit():
#     text = "12345"
#     print(text.isdigit())


# def problem_10_anagram_sorting():
#     def is_anagram(s1, s2):
#         return sorted(s1) == sorted(s2)
#     print(is_anagram("listen", "silent"))


# def problem_11_anagram_frequency():
#     def is_anagram_freq(s1, s2):
#         if len(s1) != len(s2): 
#             return False
#         counts = {}
#         for char in s1:
#             counts[char] = counts.get(char, 0) + 1
#         for char in s2:
#             if counts.get(char, 0) == 0: 
#                 return False
#             counts[char] -= 1
#         return True
#     print(is_anagram_freq("listen", "silent"))


# def problem_12_basic_recursion():
#     def print_down(n):
#         if n <= 0: 
#             return
#         print(n)
#         print_down(n - 1)
#     print_down(3)


# def problem_13_recursive_sum():
#     def recursive_sum(n):
#         if n <= 1: 
#             return 1
#         return n + recursive_sum(n - 1)
#     print(recursive_sum(5))


# def problem_14_recursive_factorial():
#     def factorial(n):
#         if n == 1: 
#             return 1
#         return n * factorial(n - 1)
#     print(factorial(5))


# def problem_15_recursive_fibonacci():
#     def fibonacci(n):
#         if n <= 1: 
#             return n
#         return fibonacci(n - 1) + fibonacci(n - 2)
#     print(fibonacci(6))


# def problem_16_recursive_power():
#     def power(base, exp):
#         if exp == 0: 
#             return 1
#         return base * power(base, exp - 1)
#     print(power(2, 3))


# def problem_17_palindrome_checker():
#     def is_palindrome(s):
#         cleaned = s.replace(" ", "").lower()
#         return cleaned == cleaned[::-1]
#     print(is_palindrome("A nut for a jar of tuna"))


# def problem_18_vowel_counter():
#     def count_vowels(s):
#         count = 0
#         for char in s.lower():
#             if char in "aeiou": 
#                 count += 1
#         return count
#     print(count_vowels("Data Science"))


# def problem_19_title_case():
#     text = "python is fun"
#     print(text.title())


# def problem_20_starts_with():
#     text = "Data Science"
#     print(text.startswith("Data"))


# if __name__ == "__main__":
#     print("Welcome to Day 4 Practice Problems!")
#     print("good luck ")
    
    