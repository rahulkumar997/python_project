# This for the (file is Not Found - Error)
# try:
#     file = open("a_file.txt")
#     a_dictionary = {"key": "value"}
# except FileNotFoundError:
#     file= open("a_file.txt", "w")
#     file.write("something")
#     print("file is not found")
# except KeyError as a error_message:
#     print(f"The key {error_message} does not exist.")
# else:
#     content = file.read()
#     print(content)
# finally:
#     file.close()
#     print("file was closed")
    
try:
    file = open("a_file.txt")
    a_dictionary = {"key": "value"}

    print(a_dictionary["non_existent_key"])

except FileNotFoundError:
    file = open("a_file.txt", "w")
    file.write("something")
    print("File not found")

except KeyError as error_message:
    print(f"The key {error_message} does not exist.")

else:
    content = file.read()
    print(content)

finally:
    file.close()
    print("File was closed")