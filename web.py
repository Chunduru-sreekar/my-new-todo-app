import streamlit as st
from streamlit import checkbox

import functions1
todos = functions1.get_todo()
def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions1.write_todo(todos)

st.title("My Todo App")
st.subheader("This is my todo app.")
st.write("This app is to increase your productivity.")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions1.write_todo(todos)
        del st.session_state[todo]
        st.rerun()
st.text_input(label="", placeholder='add a todo...',
              on_change=add_todo, key="new_todo")

print("hello")
