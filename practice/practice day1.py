# # Day 1 Practice Problems: Python Fundamentals, Variables, Data Types & Operators


# def problem_1_basics():
#     print("Hello, Python!")


# def problem_2_variables():
#     user_age = 25
#     user_name = "Alice"
#     print(user_name, "is", user_age, "years old.")


# def problem_3_datatypes():
#     price = 19.99
#     print(type(price))


# def problem_4_type_casting():
#     str_num = "50"
#     num = int(str_num)
#     result = num + 10
#     print(result)


# def problem_5_arithmetic():
#     coffee_price = 4.50
#     num_coffees = 3
#     tax = 1.50
#     total_bill = (coffee_price * num_coffees) + tax
#     print(total_bill)


# def problem_6_modulo():
#     number = 15
#     remainder = number % 2
#     print(remainder)


# def problem_7_lists():
#     fruits = ["apple", "banana", "cherry"]
#     print(fruits[1])


# def problem_8_dictionaries():
#     student = {"name": "John", "grade": "A"}
#     print(student["grade"])


# def problem_9_comparison():
#     saved_pwd = "secret123"
#     input_pwd = "secret123"
#     is_match = (saved_pwd == input_pwd)
#     print(is_match)


# def problem_10_logical():
#     is_member = True
#     spent = 60
#     gets_discount = is_member and (spent > 50)
#     print(gets_discount)


# def problem_11_string_formatting():
#     language = "Python"
#     print(f"My favorite language is {language}.")


# def problem_12_string_methods():
#     shout = "hello"
#     print(shout.upper())


# def problem_13_length():
#     word = "Supercalifragilisticexpialidocious"
#     print(len(word))


# def problem_14_tuples():
#     coordinates = (10, 20)
#     print(coordinates)


# def problem_15_sets():
#     unique_numbers = {1, 1, 2, 3, 3, 4}
#     print(unique_numbers)


# def problem_16_swap():
#     a = 100
#     b = 200
#     a, b = b, a
#     print(a, b)


# def problem_17_assignment_operator():
#     score = 10
#     score += 50
#     print(score)


# def problem_18_membership_operator():
#     word = "alphabet"
#     print("z" in word)


# def problem_19_identity_operator():
#     list1 = [1, 2]
#     list2 = [1, 2]
#     print(list1 is list2) 


# def problem_20_precedence():
#     print(10 + 5 * 2)      
#     print((10 + 5) * 2)     


# def problem_21_string_slicing():
#     text = "Python Programming"
#     print(text[0:6])


# def problem_22_dict_keys():
#     car = {"brand": "Ford", "model": "Mustang", "year": 1964}
#     print(car.keys())


# def problem_23_dict_values():
#     car = {"brand": "Ford", "model": "Mustang", "year": 1964}
#     print(car.values())


# def problem_24_list_append():
#     colors = ["red", "green"]
#     colors.append("blue")
#     print(colors)


# def problem_25_type_error():
#     # print("Age: " + 25) 
#     print("Age: " + str(25))


# def problem_26_boolean_math():
#     print(True + True) 


# def problem_27_floor_division():
#     print(10 / 3)  
#     print(10 // 3)  

# def problem_28_exponentiation():
#     print(2 ** 5)  

# def problem_29_dynamic_typing():
#     x = 100
#     x = "Now I'm a string!"
#     print(x)


# def problem_30_string_repetition():
#     print("-" * 20)


# def problem_31_negative_indexing():
#     letters = ["a", "b", "c", "d", "e"]
#     print(letters[-1])


# def problem_32_list_membership():
#     vowels = ["a", "e", "i", "o", "u"]
#     print("x" in vowels)


# def problem_33_delete_variable():
#     temp_data = 500
#     del temp_data
   

# def problem_34_multiline_strings():
#     message = """This is a
# multiline string
# in Python!"""
#     print(message)


# def problem_35_boolean_casting():
#     print(bool(""))      
#     print(bool("Python")) 


# def problem_36_multiple_assignment():
#     x, y, z = 10, 20, 30
#     print(x, y, z)


# def problem_37_update_dictionary():
#     user = {"name": "Bob", "age": 30}
#     user["age"] = 31
#     print(user)


# def problem_38_modify_list():
#     scores = [80, 90, 100]
#     scores[0] = 85
#     print(scores)


# def problem_39_id_function():
#     a = 10
#     b = 10
#     print(id(a), id(b))


# def problem_40_comparison_chaining():
#     age = 25
#     print(18 <= age <= 30)


# def problem_41_none_type():
#     empty_val = None
#     print(type(empty_val))


# def problem_42_list_length():
#     guests = ["Alice", "Bob", "Charlie", "David"]
#     print(len(guests))


# def problem_43_dict_get():
#     config = {"theme": "dark"}
#     print(config.get("font_size"))

# def problem_44_string_replace_chaining():
#     text = "I like apples and apples"
#     final_text = text.replace("apples", "bananas").replace("like", "love")
#     print(final_text)


# def problem_45_modulo_last_digit():
#     num = 12345
#     print(num % 10) 


# def problem_46_exponentiation_sqrt():
#     print(64 ** 0.5) 


# def problem_47_fstring_math():
#     print(f"5 + 7 is {5 + 7}")


# def problem_48_list_slicing_reverse():
#     nums = [1, 2, 3, 4, 5]
#     print(nums[::-1])


# def problem_49_single_element_tuple():
#     single = (99,)
#     print(type(single))


# def problem_50_set_operations():
#     set_a = {1, 2, 3}
#     set_b = {3, 4, 5}
#     print(set_a & set_b)


# def problem_51_isalnum():
#     print("Python3".isalnum())


# def problem_52_not_in_operator():
#     print("error" not in "All systems nominal.")


# def problem_53_inequality_operator():
#     a = 10
#     b = 20
#     print(a != b)


# def problem_54_floor_div_negative():
#     print(-10 // 3)

# def problem_55_string_join():
#     words = ["Python", "is", "awesome"]
#     print(" ".join(words))


# def problem_56_string_split():
#     data = "apple,banana,cherry"
#     print(data.split(","))


# def problem_57_empty_list_bool():
#     print(bool([])) 


# def problem_58_type_comparison():
#     x = 50
#     print(type(x) == int)


# def problem_59_multi_variable_same_value():
#     a = b = c = 0
#     print(a, b, c)


# def problem_60_short_circuit_logic():
#     print(False and (10 / 0 == 0)) 


# if __name__ == "__main__":
#     print("Welcome to Day 1 Practice Problems!")
#     print("Running all problems...")
    
   