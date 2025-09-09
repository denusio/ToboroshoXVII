main_list = [45, 8, 16, 33, 27, 12, 4, 39, 22, 19,
             "sun", "moon", "river", "mountain", "cloud",
             "forest", "road", "village", "lake", "flower"]

ints = sorted([x for x in main_list if isinstance(x, int)])
strings = sorted([x for x in main_list if isinstance(x, str)])

sorted_list = ints + strings

multiples_of_two = [x for x in ints if x % 2 == 0]

uppercased_strings = [x.upper() for x in strings]

print("Основний список:", main_list)
print("Відсортований список:", sorted_list)
print("Елементи, кратні двом:", multiples_of_two)
print("Рядки капсом:", uppercased_strings)