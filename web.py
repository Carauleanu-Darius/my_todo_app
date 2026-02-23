import streamlit as st
import functions

todos = functions.get_todos()


def add_todo():
    new_todo = st.session_state["new_todo"] + '\n'
    todos.append(new_todo)
    functions.write_in_file(todos)


todos = functions.get_todos()

st.title("my Todo App")
st.subheader("This is my todo app")
st.write("This app is to increase your productivity")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo,key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_in_file(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="ENTER A TODO",
              placeholder="Add new todo...",
              on_change=add_todo, key='new_todo')
st.session_state
