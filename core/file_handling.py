import json


class FileHanding:
    def __init__(self):
        pass

    
    def load_data(file_name):
        with open("file_name.json", "r",encoding = "utf-8") as writer:
            data = json.load(writer)
        for info in data["library_data"]:
            print(info)

    