def swap_first_last(lst):
    if len(lst) < 2:
        return lst
    lst[0], lst[-1] = lst[-1], lst[0]
    return lst

numbers = [10, 20, 30, 40, 50]
print(swap_first_last(numbers))