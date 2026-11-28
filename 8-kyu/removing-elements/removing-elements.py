def remove_every_other(my_list):
    i = 1
    while i < len(my_list):
        my_list.pop(i)
        i += 1
    return my_list