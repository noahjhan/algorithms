from sorting.mergesort import mergesort
from dynamic_programming.generate_parenthesis import generateParenthesis

def main():
    print("SORTING ALGORITHMS", "\n")

    print("\t", "MERGESORT") 
    elems = [1, 2, 3, 4, 5, 10, 6, 9, 7, 8, 0, 15, 14, 13, 12, 11]
    sorted_elems = mergesort(elems)
    print("\t", elems)
    print("\t", sorted_elems)
    print()

    print("DYNAMIC PROGRAMMING", "\n")

    print("\t", "GENERATE PARENTHESIS")
    print("\t", generateParenthesis(1))
    print("\t", generateParenthesis(2))
    print("\t", generateParenthesis(3))

if __name__ == "__main__":
    main()
