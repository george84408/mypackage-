def top_n(items, n):
    """Return the top n items from the array.

    Args:
        items (list): List or array-like object.
        n (int): Number of top items to return.

    Returns:
        list: Top n items in descending order.

    Example:
        >>> top_n([8, 3, 2, 7, 4], 3)
        [8, 7, 3]
    """
    for i in range(n): # keep sorting until we have top n items
        for j in range(0, len(items)-1-i):
            if items[j] > items[j+1]: # if this item is bigger than the next
                items[j], items[j+1] = items[j+1], items[j] # swap the two items!
    
    # get last two items
    top_n = items[-n:]

    # return in descending order
    return top_n[::-1]

