import requests
# response = requests.get("https://jsonplaceholder.typicode.com/posts")
# print(response.text)
# print(response.status_code)
# print(response.json())
# response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userid": 1})
# print(response.text)
# payload = {"userId":73,"id":858,"title":"premik gadi prema kadha","body": "neek prema endhukura gutle"}
# response = requests.post("https://jsonplaceholder.typicode.com/posts",data = payload)
# print(response.text)
# response = requests.post("https://jsonplaceholder.typicode.com/posts",json = payload)
# print(response.text)
# response = requests.put("https://jsonplaceholder.typicode.com/posts/1",data = payload)
# print(response.text)
# headers = {"Authorization": "Bearer token"}
# response = requests.put("https://jsonplaceholder.typicode.com/posts/1", data=payload,
# headers=headers)
# print(response.status_code)
new_name = "premik"
response = requests.put("https://jsonplaceholder.typicode.com/posts/1",json = {"title": new_name})
print(response.status_code)
response = requests.get("https://jsonplaceholder.typicode.com/posts")
print(response.text)
response = requests.put("https://jsonplaceholder.typicode.com/posts/1",data = {"title": "premik"})
print(response.text)
response = requests.delete("https://jsonplaceholder.typicode.com/posts",params = {"id":1})
print("ans:",response.text)
