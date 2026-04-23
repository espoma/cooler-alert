import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# Configuration
EMAIL_ADDRESS = 'marcolhin@gmail.com'  # Your Gmail
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')  # App password from env
RECIPIENT_EMAIL = 'marcolhin@gmail.com'

# URLs to check
URLS = [
    'https://www.rentomojo.com/bangalore/search?q=cooler',  # Added ?q=cooler assuming search
    'https://www.furlenco.com/bengaluru/air-conditioners-on-rent?srsltid=AfmBOoolaDxyEMJp3rYCXdOm_0DoE3Tp-hvRGmPFcTknxPHgP6u38RP1'
]

def check_availability(url):
    try:
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Simple check: look for "cooler" or "air conditioner" and not "out of stock"
        text = soup.get_text().lower()
        if 'cooler' in text or 'air conditioner' in text:
            if 'out of stock' not in text:
                return True
        return False
    except Exception as e:
        print(f"Error checking {url}: {e}")
        return False

def send_email(subject, body):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_ADDRESS, RECIPIENT_EMAIL, text)
        server.quit()
        print("Email sent successfully")
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    available_sites = []
    for url in URLS:
        if check_availability(url):
            available_sites.append(url)
    
    if available_sites:
        subject = "Cooler Available Alert!"
        body = f"Coolers are now available on the following sites:\n" + "\n".join(available_sites)
        send_email(subject, body)
    else:
        print("No coolers available yet.")

if __name__ == "__main__":
    main()