data = [
    [[2, 1, 4, 2, 3, 6], {1, 2, 3, 4, 2, 6}, (1, 2, 3, 4, 2, 6)],
    [[5, 7, 5, 9], {5, 7, 9}, (5, 7, 5, 9)]
]

# LOOP THROUGH MULTIDIMENSIONAL ARRAY
for row in data:
    my_list, my_set, my_tuple = row

    print("Original List:", my_list)
    print("Original Set:", my_set)
    print("Original Tuple:", my_tuple)

    # LENGTH
    print("Length of List:", len(my_list))
    print("Length of Set:", len(my_set))
    print("Length of Tuple:", len(my_tuple))

    # ADDING ELEMENT
    my_list.append(7)          # works
    my_set.add(7)              # works
    # my_tuple.append(7) ❌ not allowed (tuple is fixed)

    print("\nAfter Adding 7:")
    print("List:", my_list)
    print("Set:", my_set)
    print("Tuple (unchanged):", my_tuple)

    # REMOVING ELEMENT
    if 6 in my_list:
        my_list.remove(6)

    if 6 in my_set:
        my_set.remove(6)

    # Tuple cannot remove ❌

    print("\nAfter Removing 6:")
    print("List:", my_list)
    print("Set:", my_set)
    print("Tuple (unchanged):", my_tuple)

    # COUNT (only works in list and tuple)
    print("\nCount of 2 in List:", my_list.count(2))
    print("Count of 2 in Tuple:", my_tuple.count(2))
    # Set has no count ❌

    # LOOPING
    print("\nLooping List:")
    for i in range(len(my_list)):
        print(my_list[i], end=" ")

    print("\nLooping Set:")
    for item in my_set:
        print(item, end=" ")

    print("\nLooping Tuple:")
    for item in my_tuple:
        print(item, end=" ")

    print("\n" + "-"*40)