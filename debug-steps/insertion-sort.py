"""
Exercise 3

PART 1: Gather Information
Gather information about the source of the error and paste your findings here. E.g.:
- What is the expected vs. the actual output? Expected: [1, 2, 3, 5, 6], Actual: IndexError
- What error message (if any) is there? IndexError: list index out of range
- What line number is causing the error? Line 26
- What can you deduce about the cause of the error? The variable j is being decremented without proper bounds checking, leading to an attempt to access an index that is out of range.


PART 2: State Assumptions
State your assumptions here or say them out loud to your partner ...
Make sure to be SPECIFIC about what each of your assumptions is!
HINT: It may help to draw a picture to clarify what your assumptions are.
1. i represents the current element being inserted into the sorted portion.
2. key stores the value that needs to be inserted.
3. j represents the index immediately before the current element.

Answer:
line 26, in insertion_sort
    while key < arr[j] :
IndexError: list index out of range

This index error happens when j -= 1 makes j < 1.  This can be solved by adding an additional constraint to the while loop, while j >= 0 and key < arr[j].
"""

def insertion_sort(arr):
    """Performs an Insertion Sort on the array arr."""
    for i in range(1, len(arr)):
        key = arr[i]

        j = i-1
        while j>= 0 and key < arr[j] :
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr

if __name__ == '__main__':
    print('### Problem 3 ###')
    answer = insertion_sort([5, 2, 3, 1, 6])
    print(answer)
