def get_num_words(filepath):
    with open(filepath) as file:
        book = file.read()
        return len(book.split())


def countAppearence(filepath):
    appearence = {}
    with open(filepath) as file:
        book = file.read().lower()
    for i in book:
        if i in appearence:
            appearence[i] += 1
        else:
            appearence[i] = 1
    return appearence
