import json
def save_credentials(filename:str,object:list) -> None: 
    with open(filename,'w',encoding='utf-8') as file: 
        json.dump(object,file,indent=4) 
def load_credentials(filename:str) -> None: 
    with open(filename,'r',encoding='utf-8') as file: 
        return json.load(file) 