
class Browser_Utils:
    def __init__(self, driver):
        self.driver = driver

    def getTitle(self):
        return self.driver.title
