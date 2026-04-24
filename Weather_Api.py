import requests
import smtplib
from email.message import EmailMessage 
EMAIL_ADDRESS="emailtesterpy2@gmail.com"
EMAIL_PASSWORD="ravifwglahtvadfy"
to_address = "eyadsamehsobhy@gmail.com"
def get_weather():

    api_key = "f30cee1ed3d148a381d124009262404"
    location = "Cairo"
    url = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={location}&days=1&aqi=no&alerts=no"

    try:

        response = requests.get(url)
        data = response.json()

        city = data["location"]["name"]
        temp_c = data["current"]["temp_c"]
        temp_f = data["current"]["temp_f"]
        condition = data["current"]['condition']["text"]

        return f"Good morning from {city}!, the current temperature is {temp_c} in celisus and {temp_f} in fehrenheit. current weather condition is {condition}"
    except Exception as e:
        return f"error fetching data {e}"
    
def email_Sender(body: str):
    msg = EmailMessage()
    msg["Subject"] = "Daily weather update"
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_address
    msg.set_content(body)
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
        print("Succsecully sent")
    except Exception as e:
        print(f"email failed to send {e}")


report = get_weather()

email_Sender(report)







