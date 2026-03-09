from playwright.sync_api import Page

class Step1Page:

    def __init__(self, page: Page):
        self.page = page

        # Item selectors
        self.golf_bag_add = "button[aria-label='Increase Golf Bags count']"
        self.standard_size = ("div[role='radiogroup'] span[role='radio']:has-text('Standard')")
        self.standard_selected = ("div[role='radiogroup'] span[role='radio'][aria-checked='true']:has-text('Standard')")


        # Date selectors
        self.delivery_date_dropdown = "button[aria-expanded]:visible"
        self.date_option = lambda date: f"//div[@aria-label='{date}']"
        self.next_month = "button:has(span.icon-arrow-right)"


        # Service level
        self.service_level = lambda level: f"//span[contains(text(),'{level}')]"

        # Order summary
        self.summary_item = lambda text: f"[aria-label='Shipping'] span.type-body-8:has-text('{text}')"
        self.shipping_details = "//button[.//strong[@aria-label='Shipping']]"

        self.next_traveler_details = "//button[text()='Next: Traveler Details']"


    def add_golf_bag(self):
        self.page.locator(self.golf_bag_add).first.click()

    def ensure_standard_selected(self):
        if (
        self.page.locator(self.standard_selected).first.is_visible()
        ):
            return

        self.page.locator(self.standard_size).click()


    def pick_delivery_date(self, date):
        self.page.locator(self.delivery_date_dropdown).first.click()
        # Loop through months until date is found
        for _ in range(12):
            if self.page.locator(self.date_option(date)).count() > 0:
                self.page.locator(self.date_option(date)).click()
                return
            self.page.locator(self.next_month).click()

        # If not found after 12 months
        raise Exception(f"Date not found: {date}")


    def choose_service_level(self, level):
        self.page.click(self.service_level(level))

    def open_shipping_section(self):
        button = self.page.locator(self.shipping_details)
        expanded = button.get_attribute("aria-expanded")

        if expanded == "false":
            button.click()


    def validate_summary(self, text):
        assert self.page.locator(self.summary_item(text)).is_visible()

    def go_to_step2(self):
        self.page.locator(self.next_traveler_details).click()

    def click_continue(self):
        locator = self.page.locator("button:has-text('Continue as a guest')")

        if locator.is_visible():
            locator.click()


    def assert_step2_loaded(self):
        self.page.locator("//h2[contains(text(), 'Traveler Details')]").wait_for(state="visible")
        assert self.page.locator("//h2[contains(text(), 'Traveler Details')]").is_visible()
        assert self.page.locator("label:has-text('First name')").is_visible()

    