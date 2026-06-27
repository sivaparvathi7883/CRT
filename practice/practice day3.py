# # Day 3 Practice Problems: Strings, Lists, and Functions


# def problem_1_string_indexing():
#     word = "Developer"
#     print(word[0], word[-1])


# def problem_2_list_indexing():
#     nums = [10, 20, 30, 40, 50]
#     print(nums[2])


# def problem_3_string_slicing():
#     text = "PythonProgramming"
#     print(text[0:6])


# def problem_4_list_slicing():
#     items = ["apple", "banana", "cherry", "date", "elderberry"]
#     print(items[1:4])


# def problem_5_slicing_steps():
#     numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
#     print(numbers[1::2])


# def problem_6_reverse_string():
#     word = "hello"
#     print(word[::-1])


# def problem_7_basic_function():
#     def say_hello():
#         print("Hello, World!")
#     say_hello()


# def problem_8_function_with_parameters():
#     def multiply(a, b):
#         return a * b
#     print(multiply(5, 4))


# def problem_9_default_arguments():
#     def greet(name, msg="Welcome"):
#         print(f"{msg}, {name}!")
#     greet("Alice")
#     greet("Bob", "Good morning")


# def problem_10_args():
#     def sum_all(*args):
#         return sum(args)
#     print(sum_all(1, 2, 3, 4, 5))


# def problem_11_kwargs():
#     def print_info(**kwargs):
#         for key, value in kwargs.items():
#             print(f"{key}: {value}")
#     print_info(name="John", age=30)
# counter = 0

# def problem_12_global_scope():
#     global counter
#     counter += 1
#     print(f"Counter incremented to: {counter}")


# def problem_13_list_concatenation():
#     list1 = [1, 2]
#     list2 = [3, 4]
#     list3 = list1 + list2
#     print(list3)


# def problem_14_string_repetition():
#     print("Ha" * 5)


# def problem_15_function_calling_function():
#     def square(x):
#         return x * x
#     def sum_of_squares(x, y):
#         return square(x) + square(y)
#     print(sum_of_squares(3, 4))


# def problem_16_return_vs_print():
#     def add_print(a, b):
#         print(a + b)
#     def add_return(a, b):
#         return a + b
    
#     res1 = add_print(2, 2)   
#     res2 = add_return(2, 2) 
#     print(f"Result from print function: {res1}")
#     print(f"Result from return function: {res2}")


# def problem_17_recursive_countdown():
#     def countdown(n):
#         if n <= 0:
#             print("Blastoff!")
#         else:
#             print(n)
#             countdown(n - 1)
#     countdown(3)


# def problem_18_string_immutability():
#     text = "Cat"
#     text = "B" + text[1:]
#     print(text)


# def problem_19_list_mutability():
#     nums = [1, 2, 3]
#     nums[0] = 99
#     print(nums)


# def problem_20_slice_assignment():
#     nums = [1, 2, 3, 4, 5]
#     nums[1:3] = [8, 9]
#     print(nums)


# if __name__ == "__main__":
#     print("Welcome to Day 3 Practice Problems!")
#     print("good morning")
    
   