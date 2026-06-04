from selenium import webdriver
import os
from selenium.common import ElementClickInterceptedException, NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

WEEKDAY="Sat"
YEAR="2026"
CLASS_TIME="1800"

ACCOUNT_EMAIL = os.environ.get("ACCOUNT_EMAIL")
ACCOUNT_PASSWORD = os.environ.get("ACCOUNT_PASSWORD")

GYM_WEBSITE="https://appbrewery.github.io/gym/"

next_weekday=None
book_btn=None
already_booked_or_waitlisted_counter = 0
waitlist_joined_counter = 0
booked_counter = 0

def get_class_info():
    global book_btn
    global next_weekday
    day_group = book_btn.find_element(By.XPATH, "./ancestor::div[contains(@id, 'day-group-')]")
    class_titles = day_group.find_elements(By.TAG_NAME, "h3")

    class_names = [class_title.text for class_title in class_titles]

    class_times = day_group.find_elements(By.CSS_SELECTOR, "p[id^='class-time-']")
    class_times = [class_time.text.replace("Time:", "").strip() for class_time in class_times]
    index = None
    if "6:00 PM" in class_times:
        index = class_times.index("6:00 PM")

    return f"{class_names[index]} on {next_weekday} at {class_times[index]}"

def book_class(week):

    global booked_counter,already_booked_or_waitlisted_counter,waitlist_joined_counter
    global book_btn
    global next_weekday

    wait.until(ec.presence_of_element_located((By.CLASS_NAME, "Schedule_dayTitle__YBybs")))

    upcoming_classes = [classes.text for classes in driver.find_elements(By.CLASS_NAME, "Schedule_dayTitle__YBybs")]
    for day in week:
        for upcoming_class in upcoming_classes:
            if day in upcoming_class:
                next_weekday = upcoming_class

        try:
            date = ""
            date = f'{next_weekday
            .replace(day, "")
            .replace(",", "")
            .replace("Tomorrow", "")
            .replace("Today", "")
            .replace("(", "")
            .replace(")", "")
            .strip()
            } {YEAR}'
        except AttributeError:
            print(f"🚩Error: {day} not found")
            return

        dt_object = datetime.strptime(date, '%b %d %Y')

        numeric_date = dt_object.strftime('%Y-%m-%d')
        # book-button-spin-2026-01-29-0800

        btn_id = f"book-button-spin-{numeric_date}-{CLASS_TIME}"
        try:
            wait.until(ec.presence_of_element_located((By.ID, btn_id)))
        except TimeoutException:
            print(f"{get_class_info()} not found!")
            return
        else:
            msg = ""
            book_btn = driver.find_element(By.ID, btn_id)
            if book_btn.text == "Booked":
                msg = f"🗓️Already booked: {get_class_info()}"
                print(msg)
                already_booked_or_waitlisted_counter += 1
            elif book_btn.text == "Waitlisted":
                msg = f"🗓️Waitlisted: {get_class_info()}"
                print(msg)
                waitlist_joined_counter += 1
            elif book_btn.text == "Join Waitlist":
                msg = f"📌Joined waitlist: {get_class_info()}"
                print(msg)
                try:
                    book_btn.click()
                except ElementClickInterceptedException:
                    driver.execute_script("window.scrollBy(0, -250)")
                    book_btn.click()
                finally:
                    waitlist_joined_counter += 1
            else:

                try:
                    book_btn.click()
                except ElementClickInterceptedException:
                    driver.execute_script("window.scrollBy(0, -250)")
                    book_btn.click()
                finally:
                    msg=f"📌Booked : {get_class_info()}"
                    print(msg)
                    booked_counter += 1

def print_booking_summary():
    global booked_counter, already_booked_or_waitlisted_counter, waitlist_joined_counter
    print("--------BOOKING SUMMARY-------")
    print(f"New bookings: {booked_counter}")
    print(f"Waitlists joined: {waitlist_joined_counter}")
    print(f"Already booked/waitlisted: {already_booked_or_waitlisted_counter}")
    print(f"Total bookings processed: {booked_counter + waitlist_joined_counter 
                                       + already_booked_or_waitlisted_counter}")

#----------------------------VERIFYING BOOKINGS------------------------------------#

def verify_bookings():
    all_timings=[]
    # print("\n")
    print("--------VERIFYING BOOKINGS-------")
    my_bookings_page=driver.find_element(By.ID, "my-bookings-link")
    my_bookings_page.click()
    wait.until(ec.presence_of_element_located((By.CLASS_NAME, "MyBookings_bookingCard__VRdrR")))
    all_cards=driver.find_elements(By.CLASS_NAME, "MyBookings_bookingCard__VRdrR")


    for card in all_cards:
        all_timings.append(card.find_element(By.CSS_SELECTOR,value=".MyBookings_bookingDetails__QG0l_ p")
                           .text
                           .replace("When:","")
                           .strip()
                           )

    for weekday in weeks:
        if any(weekday in timing for timing in all_timings):
            print(f"✅ Verified booking for {weekday}")
        else:
            print(f"❌ Missing bookings for {weekday}")

def retry(func, retries=7, parameters=None):

    for i in range(retries):
        if parameters:
            func(parameters)
        else:
            func()
        time.sleep(3)
        try:
            #   .ClassCard_errorMessage__Xwjwz
            #   .Login_errorMessage__5r698
            driver.find_element(By.CSS_SELECTOR,'[class*="errorMessage"]')
        except NoSuchElementException:
            print(f"Attempt {i}: Pass")
            return
        else:
            print(f"Attempt {i}: Fail")

    print("Ran out of attempts")

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")

options = webdriver.ChromeOptions()
options.add_argument(f"--user-data-dir={user_data_dir}")
options.add_experimental_option("detach", True)
driver=webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 3)
driver.get(GYM_WEBSITE)

#--------------------------------Automatic Login-----------------------------------------#

def login():

    login_btn=wait.until(ec.element_to_be_clickable(driver.find_element(By.ID,"login-button")))
    login_btn.click()

    email_input=wait.until(ec.presence_of_element_located((By.ID,"email-input")))
    email_input.clear()
    email_input.send_keys(ACCOUNT_EMAIL)

    password_input=driver.find_element(By.ID,"password-input")
    password_input.clear()
    password_input.send_keys(ACCOUNT_PASSWORD)
    try:
        login_btn=wait.until(ec.element_to_be_clickable((By.ID,"submit-button")))
    except NoSuchElementException:
        login_btn=driver.find_element(By.ID,"submit-button")
        login_btn.click()
    else:
        login_btn.click()

    # driver.implicitly_wait(3)

#---------------------------Booking class on Weekday------------------------------#

weeks=["Tue","Thu"]

# for day in weeks:
#     book_class(day)
#
# print_booking_summary()
#
# verify_bookings()

retry(login)
retry(book_class,parameters=weeks)
retry(verify_bookings)
print_booking_summary()
time.sleep(3)

driver.quit()