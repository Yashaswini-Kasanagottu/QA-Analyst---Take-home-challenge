from playwright.sync_api import Page

class BookingPage:

    def __init__(self, page):
        self.page = page
        self.origin = "xpath=//*[@placeholder='Where from?']"
        self.destination = "xpath=//*[@placeholder='Where to?']"
        self.one_way = "xpath=//span[text()='One way']"
        self.continue_btn = "xpath=//button[text()='Get started']"

    def open(self, url):
        self.page.goto(url)

    def select_one_way(self):
        self.page.click(self.one_way)

    def enter_origin(self, address):
        self.page.fill(self.origin, address)

    def enter_destination(self, address):
        self.page.fill(self.destination, address)

    def click_continue(self):
        self.page.click(self.continue_btn)

    def assert_loaded(self):
        assert self.page.locator("text=Item Details").is_visible()