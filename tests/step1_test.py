import pytest
from playwright.sync_api import sync_playwright
from pages.step1_page import Step1Page
from config import BASE_URL
from pages.booking_page import BookingPage

origin = "1234 Main Street, Los Angeles, CA, USA"
destination = "4321 Main St, Miami Lakes, FL, USA"

def test_booking_step1():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=700)
        page = browser.new_page()

        booking = BookingPage(page)

        booking.open(BASE_URL)
        step1 = Step1Page(page)


        # Assertion 1
        assert page.url != ""
        page.click("//button[@aria-haspopup='listbox']")
        
        booking.select_one_way()
        page.click('xpath=//*[@placeholder="Where from?"]')
        booking.enter_origin(origin)
        page.locator("div[role='option']:visible").nth(1).click()


        page.click('xpath=//*[@placeholder="Where to?"]')
        booking.enter_destination(destination)
        option = page.locator("div[role='option']").filter(has_text=destination).nth(1)
        option.click()
        booking.click_continue()
        

        assert page.url != BASE_URL
        page.locator("//button[text()='I understand']").click()
        assert page.locator("text=Item Details").is_visible()

        # Add golf bag
        step1.add_golf_bag()

        # validate selected standard size
        step1.ensure_standard_selected()
        assert page.locator("div:has-text('Standard')").first.is_visible()


        # Pick delivery date
        step1.pick_delivery_date("April 8, 2026")   

        # Choose service level
        step1.choose_service_level("Ground")  

        step1.open_shipping_section()

        # Validate summary
        step1.validate_summary("Golf Bags")
        step1.validate_summary("Standard")

        # Proceed to Step 2 by clicking the Next button after completing all Step 1 inputs
        step1.go_to_step2()

        step1.click_continue()
        
        # Verify that Step 2 (Traveler Details) has successfully loaded and is visible
        step1.assert_step2_loaded()
        

        