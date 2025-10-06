import json
from typing import TypedDict, List, Optional
from tabulate import tabulate


class Todo(TypedDict):
    id: int
    text: str
    completed: bool


def get_todo(**kwargs) -> Optional[Todo | List[Todo]]:

    with open("files/todos.json", "r") as file:
        todos = json.load(file)

    id = kwargs.get("id")
    text = kwargs.get("text")
    completed = kwargs.get("completed")

    results = todos

    if id is not None:
        results = list(filter(lambda todo: todo["id"] == id, todos))

    if text is not None:
        results = [
            todo for todo in results if text.lower() in todo.get("text", "").lower()
        ]

    if completed is not None:
        results = [
            todo for todo in results if completed == todo.get("completed", False)
        ]

    # if id is not None:
    #     return results[0] if results else None

    return results


def set_todo(newTodo: Todo, id=None) -> Optional[List[Todo]]:
    with open("files/todos.json", "r") as file:
        existing_todos: List[Todo] = json.load(file)

    if id is not None:
        updateSucces = False
        for todo in existing_todos:
            if todo["id"] == id:

                todo["text"] = (
                    newTodo.get("text") if newTodo.get("text") else todo["text"]
                )
                todo["completed"] = (
                    newTodo.get("completed")
                    if newTodo.get("completed")
                    else todo["text"]
                )
                updateSucces = True
                break  # Stop after finding

        if not updateSucces:

            return "Todo not found!"
    else:
        lastId = existing_todos[-1].get("id") if existing_todos else 0
        newTodo["id"] = lastId + 1
        existing_todos.append(newTodo)

    with open("files/todos.json", "w") as outfile:
        json.dump(existing_todos, outfile, indent=2)

    return existing_todos


def delete_todo(id=None):
    if id is None:
        print("You must provide an ID")
        return

    with open("files/todos.json", "r") as file:
        existing_todos: List[Todo] = json.load(file)

    deleted_todo = None
    for idx, todo in enumerate(existing_todos):
        if todo["id"] == id:
            existing_todos.pop(idx)
            deleted_todo = todo
            break  # Stop after finding

    if not deleted_todo:
        return "Todo not found!"
    else:
        with open("files/todos.json", "w") as outfile:
            json.dump(existing_todos, outfile, indent=2)
            print("Todo", delete_todo, " has bed deleted!")
        return deleted_todo


def option_add_todo():
    todo_text = input("\nTodo text: ")
    todo_status = input("\nTodo Completed status (1 True/ 2 False): ")

    print(
        set_todo(
            {"completed": "true" if todo_status == "1" else False, "text": todo_text}
        )
    )


def option_update_todo():
    todo_id = int(input("\n Id of todo you want to edit: "))
    todo_text = input("\nTodo text: ")
    todo_status = input("\nTodo Completed status (1 True/ 2 False): ")

    print(
        set_todo(
            {
                "completed": "true" if todo_status == "1" else False,
                "text": todo_text,
            },
            todo_id,
        )
    )


def option_delete_todo():
    todo_id = int(input("\n Id of todo you want to DELETE: "))

    print("\nare you SURE you want to delete this todo:")
    print(tabulate(get_todo(id=todo_id), headers="keys", tablefmt="grid"))

    confirm_delete = input("\ntype '1' to confirm: ")
    if confirm_delete == "1":
        print(delete_todo(id=todo_id))
    else:
        print("you are a weakling....navigating home:")


def foo():
    while True:
        # Display menu
        print("\n=== Todo App ===")
        print("1. Add Todo")
        print("2. Update Todo")
        print("3. Delete Todo")
        print("4. Exit")

        print(tabulate(get_todo(), headers="keys", tablefmt="grid"))

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            option_add_todo()
        elif choice == "2":
            option_update_todo()
        elif choice == "3":
            option_delete_todo()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    foo()
