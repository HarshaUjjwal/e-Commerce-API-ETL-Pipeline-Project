import requests
import pandas as pd

url = "https://fakestoreapi.com/products"
response = requests.get(url)
json_data = response.json()

df = pd.json_normalize(json_data)
print(df.head)