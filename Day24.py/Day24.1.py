# # `file = open("text Editor file")` is opening a file named "text Editor file" in read mode and
# # assigning the file object to the variable `file`.
# file = open("text Editor file")
# # `file.read()` is a method in Python that reads the contents of the file that is currently
# # open and returns it as a string. In this case, it is reading the contents of the file
# # named "text Editor file" and storing it in the variable `contents`.
# contents = file.read()
# print(contents)
# # `file.close()` is a method in Python that is used to close the file object. When you are done
# # working with a file, it is important to close it using `file.close()` to release the resources
# # associated with the file and ensure that any changes made to the file are saved properly.
# file.close()

with open("C:\Users\kumar\OneDrive\Documents\Desktop\100 Days of Python code Challange\Day24.py\my_file.text") as file:
    content = file.read()
    print(content)