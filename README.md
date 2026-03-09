# Ship Sticks QA Automation Assignment

## Overview
This project contains automation tests for validating Step 1 of the Ship Sticks booking flow using Playwright with Python.

## Framework Design
The project follows the Page Object Model (POM) structure to keep test logic and page interactions separated.

## Project Structure

pages/
- booking_page.py
- step1_page.py

tests/
- step1_test.py

config.py  
requirements.txt

## Tools Used
- Python
- Playwright
- Pytest

## Setup Instructions

Install dependencies: pip install -r requirements.txt

Install Playwright browsers: playwright install

## Run Tests

Execute the following command to run the automated tests: 

python -m pytest