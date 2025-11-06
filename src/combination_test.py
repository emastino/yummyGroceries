from itertools import chain, permutations

def get_all_ordered_combinations(data_list):
    """
    Generates all ordered combinations (permutations of all possible lengths)
    from a given list.

    Args:
        data_list: The input list of elements.

    Returns:
        A list of tuples, where each tuple represents an ordered combination.
    """
    all_combinations = []

        # permutations(data_list, r) generates all permutations of length r
        # chain.from_iterable flattens the list of iterators into a single iterator
    all_combinations.extend(list(permutations(data_list, len(data_list) )))
    return all_combinations

# Example usage:
my_list = [1, 2, 3, 4, 5]
result = get_all_ordered_combinations(my_list)
print(result)