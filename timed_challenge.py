def remove_duplicates_keep_order(items):
    if not isinstance(items, list):
        return []
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

if __name__ == "__main__":
    print(remove_duplicates_keep_order(["apple", "banana", "apple", "kiwi", "banana"]))  # ["apple", "banana", "kiwi"]
    print(remove_duplicates_keep_order(["cat", "dog", "cat", "mouse"]))                    # ["cat", "dog", "mouse"]
    print(remove_duplicates_keep_order([]))                                               # []
    print(remove_duplicates_keep_order(["a", "a", "a"]))                                   # ["a"]
    print(remove_duplicates_keep_order("not a list"))     