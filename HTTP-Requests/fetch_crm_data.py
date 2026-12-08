import pandas as pd
import requests

#Fetch CRM data

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url, timeout=10)

#Verifying if the status_code is 200

if response.status_code == 200:
    data = response.json()

    #Passing all the data into a DataFrame

    df_users = pd.DataFrame(data)
    print(df_users.head())
    print(df_users.info())
    
else:
    print(f"Error HTTP: {response.status_code}")