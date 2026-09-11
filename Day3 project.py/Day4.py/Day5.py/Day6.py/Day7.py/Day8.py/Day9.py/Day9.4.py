# Nesting in a list in Dictionary
capital = {
    "India": "New Delhi",
    "Russia": "Moscow",
    "Poland": "Warsaw"
}
# using the nested list in the dictionary
# travel_log = {
#     "india": ["New Delhi", "Kolkata", "Patna"],
#     "Russia": ["Moscow", "saint petersburg"]
# }
# print Kolkata
# print(travel_log["india"][1])
# nested_list = ["A" , "B", ["C", "D"]]
# print(nested_list[2])
# Now print a key value
# How to print List inside the List
# And Dictionary inside the dictionary
travel_log = {
    # The code snippet you provided is creating a dictionary called `travel_log` that contains nested
    # dictionaries for countries "India" and "Russia". Each country dictionary contains keys for
    # "Cities_visited" and "Total_visiting".
    "india":{
        "Cities_visited":["New Delhi", "Kolkata", "Patna"],
        "Total_visiting": 3
    },
    # The code snippet you provided is adding a nested dictionary for the country "Russia" within the
    # `travel_log` dictionary. This nested dictionary for "Russia" contains two key-value pairs:
    "Russia": {
        "Cities_visited":["Moscow", "saint petersburg"],
        "Total_visiting": 2
    },
    
}
print(travel_log['india']["cities_visited"][2])