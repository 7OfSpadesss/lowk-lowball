import json


def load_json(path):
    with open(path, 'r') as f: # read only as we are not doing any operations in the API (till now)
        data = json.load(f)
        return data
        
def load_formatter(id, path):
    return load_json(path)[id]