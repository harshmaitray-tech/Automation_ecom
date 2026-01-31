
import random
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Chrome options to avoid bot detection
chrome_options = Options()
chrome_options.add_argument('--disable-blink-features=AutomationControlled')
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)

# initialize webdriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
wait = WebDriverWait(driver, 30)

try:
    # Open URL and maximize window
    driver.get('http://tutorialsninja.com/demo/')
    driver.maximize_window()

    # Wait for page to fully load (bypass Cloudflare check)
    print("Waiting for page to load...")
    time.sleep(5)

    # Wait until title changes from "One moment, please..."
    WebDriverWait(driver, 30).until_not(EC.title_contains("One moment"))
    print(f"Page loaded! Title: {driver.title}")

    # phones button
    phones = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, 'Phones & PDAs')))
    phones.click()

    # iphone
    iphone = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, 'iPhone')))
    iphone.click()
    time.sleep(1)

    # first picture
    first_pic = driver.find_element(By.XPATH, '//ul[@class="thumbnails"]/li[1]')
    first_pic.click()
    time.sleep(2)

    # next picture
    next_click = driver.find_element(By.XPATH, '//button[@title="Next (Right arrow key)"]')

    for i in range(0, 5):
        next_click.click()
        time.sleep(1)

    # save screenshot
    driver.save_screenshot('screenshot#' + str(random.randint(0, 101)) + '.png')

    # close
    x_button = driver.find_element(By.XPATH, '//button[@title="Close (Esc)"]')
    x_button.click()
    time.sleep(1)

    # quantity
    quantity = driver.find_element(By.ID, 'input-quantity')
    quantity.clear()
    time.sleep(0.5)
    quantity.send_keys('2')
    time.sleep(0.5)

    # add to cart
    add_to_button = driver.find_element(By.ID, 'button-cart')
    add_to_button.click()
    time.sleep(2)

    # Hover over Laptops & Notebooks menu
    laptops = wait.until(EC.presence_of_element_located((By.LINK_TEXT, 'Laptops & Notebooks')))
    action = ActionChains(driver)
    action.move_to_element(laptops).perform()
    time.sleep(2)

    # Click Show All - wait for it to be visible
    laptops_2 = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, 'Show All')))
    laptops_2.click()
    time.sleep(1)

    # click on HP laptop - wait for it
    HP = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, 'HP LP3065')))
    HP.click()
    time.sleep(1)

    # scroll
    add_to_button_2 = wait.until(EC.presence_of_element_located((By.ID, 'button-cart')))
    driver.execute_script("arguments[0].scrollIntoView();", add_to_button_2)
    time.sleep(1)

    # calendar - wait for it
    calendar = wait.until(EC.element_to_be_clickable((By.XPATH, '//i[@class="fa fa-calendar"]')))
    calendar.click()
    time.sleep(1)

    next_click_calendar = driver.find_element(By.XPATH, '//th[@class="next"]')
    month_year = driver.find_element(By.XPATH, '//th[@class="picker-switch"]')

    # year:2022 month:december
    while month_year.text != 'December 2022':
        next_click_calendar.click()
        month_year = driver.find_element(By.XPATH, '//th[@class="picker-switch"]')
    time.sleep(2)

    # day 31
    calendar_date = driver.find_element(By.XPATH, '//td[text()="31"]')
    calendar_date.click()
    time.sleep(2)

    # add to button
    add_to_button_2.click()
    time.sleep(1)

    # Checkout
    go_to_cart = driver.find_element(By.ID, 'cart-total')
    go_to_cart.click()
    time.sleep(1)

    checkout = driver.find_element(By.XPATH, '//p[@class="text-right"]/a[2]')
    checkout.click()
    time.sleep(1)

    # click on guest account
    guest = driver.find_element(By.XPATH, '//input[@value="guest"]')
    guest.click()

    # click continue 1
    continue_1 = driver.find_element(By.ID, 'button-account')
    continue_1.click()
    time.sleep(1)

    # scrolling
    step_2 = driver.find_element(By.XPATH, '//a[text()="Step 2: Billing Details "]')
    driver.execute_script("arguments[0].scrollIntoView();", step_2)
    time.sleep(2)

    # first name
    first_name = driver.find_element(By.ID, 'input-payment-firstname')
    first_name.clear()
    first_name.send_keys('test_first_name')
    time.sleep(0.5)

    # last_name
    last_name = driver.find_element(By.ID, 'input-payment-lastname')
    last_name.clear()
    last_name.send_keys('test_last_name')
    time.sleep(0.5)

    # email
    email = driver.find_element(By.ID, 'input-payment-email')
    email.clear()
    email.send_keys('test@test.com')
    time.sleep(0.5)

    # telephone
    telephone = driver.find_element(By.ID, 'input-payment-telephone')
    telephone.clear()
    telephone.send_keys('012345678')
    time.sleep(0.5)

    # address
    address = driver.find_element(By.ID, 'input-payment-address-1')
    address.clear()
    address.send_keys('teststreet 187')
    time.sleep(0.5)

    # city
    city = driver.find_element(By.ID, 'input-payment-city')
    city.clear()
    city.send_keys('Frankfurt')
    time.sleep(0.5)

    # postcode
    postcode = driver.find_element(By.ID, 'input-payment-postcode')
    postcode.clear()
    postcode.send_keys('112233')
    time.sleep(0.5)

    # country
    country = driver.find_element(By.ID, 'input-payment-country')
    dropdown_1 = Select(country)
    time.sleep(1)
    dropdown_1.select_by_index(87)
    time.sleep(1)

    # region
    region = driver.find_element(By.ID, 'input-payment-zone')
    dropdown_2 = Select(region)
    time.sleep(1)
    dropdown_2.select_by_visible_text('Hessen')
    time.sleep(1)

    # click continue 2
    continue_2 = driver.find_element(By.XPATH, '//input[@id="button-guest"]')
    continue_2.click()
    time.sleep(1)

    # click continue 3
    continue_3 = driver.find_element(By.XPATH, '//input[@id="button-shipping-method"]')
    continue_3.click()
    time.sleep(1)

    # accept terms & conditions
    t_e = driver.find_element(By.XPATH, '//input[@name="agree"]')
    t_e.click()
    time.sleep(1)

    # click continue 4
    continue_4 = driver.find_element(By.XPATH, '//input[@id="button-payment-method"]')
    continue_4.click()
    time.sleep(3)

    # final price
    final_price = driver.find_element(By.XPATH, '//table[@class="table table-bordered table-hover"]/tfoot/tr[3]/td[2]')

    print("The final price of both products is " + final_price.text)
    time.sleep(2)

    # click on the confirmation button
    confirmation_button = driver.find_element(By.ID, 'button-confirm')
    confirmation_button.click()
    time.sleep(2)

    # success text
    success_text = driver.find_element(By.XPATH, '//div[@class="col-sm-12"]/h1')
    print(success_text.text)
    time.sleep(1)

except Exception as e:
    print(f"Error occurred: {e}")
    driver.save_screenshot('error_screenshot.png')
    print("Error screenshot saved!")

finally:
    driver.quit()
    print("Browser closed.")

