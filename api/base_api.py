import requests
from utils.yaml_reader import read_yaml

class BaseApi:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, path, headers=None, params=None):
        return requests.get(f"{self.base_url}{path}", headers=headers, params=params)

    def post(self, path, headers=None, json=None):
        return requests.post(f"{self.base_url}{path}", headers=headers, json=json)

    def put(self, path, headers=None, json=None):
        return requests.put(f"{self.base_url}{path}", headers=headers, json=json)
