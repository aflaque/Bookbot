from stats import get_num_words, countAppearence
import sys


def main():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
    else:
        argv = sys.argv[1]

    totalWord = get_num_words(sys.argv[1])
    totalApp = countAppearence(sys.argv[1])
     

    sorted_desc = dict(sorted(totalApp.items(), key=lambda item: item[1], reverse=True))

    #print(f"Found {totalWord} total words ")
    for i in sorted_desc:
        if i.isalpha() == False:
            continue 
        print(f"'{i}: {sorted_desc[i]}'")

if __name__ == "__main__":
    main()
