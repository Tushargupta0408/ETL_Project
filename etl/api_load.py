import requests
class Load:
  def API_LOAD(self):
    data=requests.get("https://jsonplaceholder.typicode.com/users")
    data_json=data.json()
    return data_json
  
