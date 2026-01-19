import configparser
from playwright.sync_api import sync_playwright
from utils.connection import PropertiesReader

class playwrightConfig:

    def __init__(self):
        config = configparser.ConfigParser()
        config.read("utils/data/config.properties")

        self.base_url = config.get("DEFAULT","BASE_URL")
        self.browser_type = config.get("DEFAULT","BROWSER")
        self.headless = config.getboolean("DEFAULT","HEADLESS")
        self.channel_type = config.get("DEFAULT","CHANNEL")

        self.properties_read = PropertiesReader()

        self.playwright = sync_playwright().start()
        self.browser = getattr(self.playwright,self.browser_type).launch(channel=self.channel_type,headless=self.headless)
        self.page = self.browser.new_page()
    
    def navigate_to(self):
        target_url = self.base_url
        self.page.goto(target_url)
        return self.page
    
    def get_property(self,key):
        return self.properties_read.get_property(key)
    
    def close(self):
        self.browser.close()
        self.playwright.stop()
