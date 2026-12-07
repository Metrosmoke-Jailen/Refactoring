# by Kami Bigdely
# Rename Method
# Reference: https://parade.com/1039985/marynliles/pick-up-lines/


"""Demonstrate descriptive function naming."""


def calculate_area_under_graph(graph):
    """Calculate the area under the provided graph."""
    # Original implementation is not provided.
    pass

def find_maximum_value(values):
    """Return the largest value in a list."""

    maximum_value = values[0]

    for value in values:
        if value > maximum_value:
            maximum_value = value

    return maximum_value

def split_sentence_into_words(sentence):
    """Split a sentence into individual words."""
    return sentence.split()

def main():
    """Demonstrate the refactored functions."""

    numbers = [5, -1, 43, 32, 87, -100]

    print(find_maximum_value(numbers))

    sentence = "If you were a vegetable, you'd be a cute-cumber."

    print(split_sentence_into_words(sentence))

if __name__ == "__main__":
    main()
