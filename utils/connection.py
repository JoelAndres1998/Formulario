import configparser

class PropertiesReader:
    def __init__(self,file_path="utils/data/config.properties"):
        self.config = configparser.ConfigParser()
        self.config.read(file_path)
    
    def get_property(self,key):
        return self.config.get("DEFAULT",key)