"""
CBSE Class 12 Computer Science (083) - Stack using a Python list
Board-style question: push the titles of books priced above 500 onto a stack,
then pop and display them until the stack is empty.
Notes: https://csip12.in/notes/data-structures-stack
Solved board questions: https://csip12.in/solved-questions/cs/stack
"""

books = [
    {"title": "Python Basics", "price": 450},
    {"title": "Data Structures", "price": 650},
    {"title": "SQL Mastery", "price": 520},
    {"title": "Networking Guide", "price": 380},
]


def is_empty(stack):
    return len(stack) == 0


def push_costly(book_list, stack):
    for book in book_list:
        if book["price"] > 500:
            stack.append(book["title"])


def pop_item(stack):
    if is_empty(stack):
        return "Underflow"
    return stack.pop()


def pop_all(stack):
    while not is_empty(stack):
        print("Popped:", pop_item(stack))
    print("Stack Empty")


if __name__ == "__main__":
    book_stack = []
    push_costly(books, book_stack)
    print("Stack:", book_stack)
    pop_all(book_stack)
