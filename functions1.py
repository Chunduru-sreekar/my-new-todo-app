FILEPATH = "web_todo.txt"
import time

now = time.strftime("%b %d,%Y %H:%M:%S")
print("it is",now)

def get_todo(filepath = 'web_todo.txt') :

    """ read the text file
    return the to-do list"""
    with open(filepath,'r') as file_read:
        todos_local= file_read.readlines()
        return todos_local


def write_todo(todos_arg, filepath='web_todo.txt'):
    """ write the text file
    and write the todos"""
    with open(filepath,'w') as file_write:
        file_write.writelines(todos_arg)

if __name__  == " main":
    print("Hello")
    print(get_todo())
