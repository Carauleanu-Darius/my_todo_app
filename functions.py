FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """gets the todos from a file"""
    with open(filepath) as f_file:
        f_todos = f_file.readlines()
    return f_todos


def write_in_file(todos_arg, filepath=FILEPATH):
    """writes todos in a file"""
    with open(filepath, 'w') as f_file:
        f_file.writelines(todos_arg)


if __name__ == "__main__":
    print("hello")
