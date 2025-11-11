import json


class FileHanding:
    def __init__(self):
        pass

    @staticmethod
    def load_data(file_name):
        with open(file_name.json, "r",encoding = "utf-8") as writer:
            data = json.load(writer)
        return data



    @staticmethod
    def dump_data(file_name: json, data: dict):
        with open(file_name.json, 'w', encoding= 'utf-8') as file:
            json.dump(data, file)