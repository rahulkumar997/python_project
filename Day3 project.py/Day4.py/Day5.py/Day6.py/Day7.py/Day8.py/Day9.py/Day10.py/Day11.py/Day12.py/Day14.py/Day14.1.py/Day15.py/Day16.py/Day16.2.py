# import prettytable
from prettytable import PrettyTable
'''The PrettyTable module (PrettyTable) is a small Python library used to display data in a clean, table format in the terminal.

Think of it as a way to turn messy output into something that looks like a proper table—like in Excel, but inside your console.'''
# Creating a pretty Table object
table = PrettyTable()
# # Setting the field names (column headers) for the table
# table.field_names = ["Name", "Age"]
# # Creating table for field names and adding rows of data to the table
# table.add_row(["Rahul", 20])
# table.add_row(["Amit", 21])
table.add_column("Name", ["Rahul", "Amit"])
table.add_column("Age", [20, 21])
table.align = "l"
# Data of the table is printed in a formatted way
print(table)

