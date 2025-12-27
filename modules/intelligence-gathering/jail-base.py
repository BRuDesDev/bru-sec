import requests

url = "https://medicine-name-and-details.p.rapidapi.com/"

querystring = {"medicineName": "auvelity"}

headers = {
    "x-rapidapi-key": "9c1d2f446cmsheaa478103899ecbp1e660cjsn38c722bc96e3",
    "x-rapidapi-host": "medicine-name-and-details.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)

print(response.json())
