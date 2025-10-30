# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 10-21-2025
# Description: Takes a list of strings and alphabetizes them, then using the insert function to make more additions
# to the already sorted list.
def string_sort(string_list):
    """
    Sorts a list of strings using insertion sort, ignoring if upper or lower case.

    Args:
        string_list(list[str]): The list of whatever strings entered to be sorted.

    Returns:
         A sorted list of some given strings, modifies it by insertion sort method.
    """
    # Start iterating from the second element since the first is assumed to be sorted which is.. (index 1)
    for i in range(1, len(string_list)):
        # The element we're trying to put in the list which is current_string
        current_string = string_list[i]

        # The key for comparison is the lowercase version of whatever the current string is.
        current_key = current_string.lower()

        # Start scanning backward from the start element just before the current one, so that would be i-1 or input-1
        j = i - 1

        # Use the lowercase version of the string at j with the current_key.
        # Move elements that come later, based on alphabetical order, than current_key
        # (case-insensitive) one position ahead. Shifts position one to the right again to create an empty space
        # for that new string to be placed. Not unlike what I did in the previous project except we're dealing
        # with strings instead of numbers. So the ordering relies on alphabetizing rather than numerically greater
        # or less than relationships.
        while j >= 0 and string_list[j].lower() >= current_key:
            string_list[j + 1] = string_list[j]
            j -= 1
        # Forgotten in my previous code as well but this step comes after we take the string from the list, compare it
        # and then create an open space. We need a command to add the newly sorted code to the string_list within the
        # correct shifted position which is exactly what this does.
        string_list[j + 1] = current_string