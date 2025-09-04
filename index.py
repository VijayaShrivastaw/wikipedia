from selenium import webdriver
from selenium.webdriver.common.by import By
import mysql.connector as mysql
import time,random


conn = mysql.connect(
    user = 'root',
    password = 'Root@1234',
    host = "localhost",
    database="wikipedia"
)


cursor = conn.cursor()

# ccreate table gdp_data(

#     id INT AUTO_INCREMENT PRIMARY KEY,
#     country VARCHAR(255),
#     imf_forecast VARCHAR(50),
#     imf_year VARCHAR(10),
#     worldbank_estimate VARCHAR(50),
#     worldbank_year VARCHAR(10),
#     un_estimate VARCHAR(50),
#     un_year VARCHAR(10)

# )
driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)')

def scroll_to_bottom():
   # Get total page height
    total_height = driver.execute_script("return document.body.scrollHeight")
    current_height = 0

    while current_height < total_height:
        # Scroll a random step like a human
        step = random.randint(100, 400)  
        current_height += step
        driver.execute_script(f"window.scrollTo(0, {current_height});")
        
        # Random pause between steps
        time.sleep(random.uniform(0.3, 1.2))

        # Update total height in case the page grows
        total_height = driver.execute_script("return (document.body.scrollHeight)/2")


scroll_to_bottom()

table = driver.find_element(By.CSS_SELECTOR, "[class*='jquery-tablesorter']")
rows =table.find_elements(By.TAG_NAME,'tr')
for row in rows[2:]:
    cols = row.find_elements(By.TAG_NAME, "td")
    if len(cols) >= 7:  
        country = cols[0].text.strip()
        imf_forecast = cols[1].text.strip()
        imf_year = cols[2].text.strip()
        worldbank_est = cols[3].text.strip()
        worldbank_year = cols[4].text.strip()
        un_est = cols[5].text.strip()
        un_year = cols[6].text.strip()

        print(country, imf_forecast, imf_year, worldbank_est, worldbank_year, un_est, un_year)
        sql = 'insert into gdp_data (country,imf_forecast,imf_year,worldbank_estimate,worldbank_year,un_estimate,un_year) values (%s,%s,%s,%s,%s,%s,%s)'
        val = (country,imf_forecast,imf_year,worldbank_est,worldbank_year,un_est,un_year)
        cursor.execute(sql,val)
        conn.commit()

cursor.close()
conn.close()

    # print(row.text.strip())

time.sleep(3)
driver.quit()