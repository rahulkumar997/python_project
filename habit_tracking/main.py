# import requests
# from datetime import datetime
#
# USERNAME = "rahul"
# TOKEN = "r4H7k9P2xL8mQ1zN"
# GRAPH_ID = "graph1"
#
# pixela_endpoint = "https://pixe.la/v1/users"
#
# user_params = {
#     "token": TOKEN,
#     "username": USERNAME,
#     "agreeTermsOfService": "yes",
#     "notMinor": "yes",
# }
#
# ## POST
# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)
#
# graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
#
# graph_config = {
#     "id": GRAPH_ID,
#     "name": "Cycling Graph",
#     "unit": "Km",
#     "type": "float",
#     "color": "ajisai"
# }
#
# headers = {
#     "X-USER-TOKEN": TOKEN
# }
#
# # response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# # print(response.text)
#
# pixel_creation_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"
#
# today = datetime.now()
# # print(today.strftime("%Y%m%d"))
#
# pixel_data = {
#     "date": today.strftime("%Y%m%d"),
#     "quantity": input("How many kilometers did you cycle today? "),
# }
#
# response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
# print(response.text)
#
# update_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"
#
# new_pixel_data = {
#     "quantity": "4.5"
# }
#
# ## PUT
# response = requests.put(url=update_endpoint, json=new_pixel_data, headers=headers)
# print(response.text)
#
#
# delete_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"
#

## DELETE
# response = requests.delete(url=delete_endpoint, headers=headers)
# print(response.text)

import requests
from datetime import datetime

USERNAME = "rahul123"   # same username as above
TOKEN = "r4H7k9P2xL8mQ1zN"
GRAPH_ID = "graph1"

headers = {
    "X-USER-TOKEN": TOKEN
}

# Create Graph
graph_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Cycling Graph",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

response = requests.post(
    url=graph_endpoint,
    json=graph_config,
    headers=headers
)

print("Graph:", response.text)

# Add Pixel
today = datetime.now()

pixel_creation_endpoint = (
    f"https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}"
)

pixel_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many kilometers did you cycle today? ")
}

response = requests.post(
    url=pixel_creation_endpoint,
    json=pixel_data,
    headers=headers
)

print("Pixel:", response.text)

print(
    f"\nGraph URL:\nhttps://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}.html"
)