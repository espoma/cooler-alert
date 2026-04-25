import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
import json
from datetime import datetime

# Configuration
EMAIL_ADDRESS = 'marcolhin@gmail.com'  # Your Gmail
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')  # App password from env
RECIPIENT_EMAIL = 'marcolhin@gmail.com'
LOG_FILE = 'cooler_alert.log'

# URLs to check
URLS = {
    'Rentomojo': 'https://www.rentomojo.com/bangalore/search?q=cooler',
    'Furlenco': 'https://www.furlenco.com/bengaluru/air-conditioners-on-rent?srsltid=AfmBOoolaDxyEMJp3rYCXdOm_0DoE3Tp-hvRGmPFcTknxPHgP6u38RP1'
}

def log_message(message):
    """Log messages to both console and file"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    full_message = f"[{timestamp}] {message}"
    print(full_message)
    with open(LOG_FILE, 'a') as f:
        f.write(full_message + '\n')

def check_availability(site_name, url):
    """Check availability on a specific site with detailed logging"""
    try:
        log_message(f"Checking {site_name}...")
        response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'})
        response.raise_for_status()
        
        log_message(f"  Status code: {response.status_code}")
        
        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text().lower()
        
        # Log page length for debugging
        log_message(f"  Page content length: {len(text)} characters")
        
        # Check for availability indicators
        keywords = ['cooler', 'air conditioner', 'ac', 'cooling']
        stock_keywords = ['out of stock', 'unavailable', 'sold out', 'no stock', 'not available']
        
        found_keywords = [k for k in keywords if k in text]
        found_stock_keywords = [k for k in stock_keywords if k in text]
        
        log_message(f"  Found keywords: {found_keywords}")
        log_message(f"  Stock status keywords: {found_stock_keywords}")
        
        # Look for product listings (heuristic)
        product_elements = soup.find_all(['div', 'span', 'p'], class_=lambda x: x and any(word in x.lower() for word in ['product', 'item', 'card', 'listing']))
        log_message(f"  Product elements found: {len(product_elements)}")
        
        # If we find product keywords AND no "out of stock", consider it available
        if found_keywords and not any(k in text for k in stock_keywords):
            log_message(f"  ✓ AVAILABLE on {site_name}")
            return True
        else:
            log_message(f"  ✗ Not available on {site_name}")
            return False
            
    except Exception as e:
        log_message(f"  ERROR checking {site_name}: {str(e)}")
        return False

def send_email(subject, body):
    """Send email notification"""
    if not EMAIL_PASSWORD:
        log_message("✗ EMAIL_PASSWORD is not set. Please export it or set the GitHub secret.")
        return
    
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        log_message("Attempting to send email...")
        log_message(f"  Using email: {EMAIL_ADDRESS}")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_ADDRESS, RECIPIENT_EMAIL, text)
        server.quit()
        log_message("✓ Email sent successfully to " + RECIPIENT_EMAIL)
    except Exception as e:
        log_message(f"✗ Failed to send email: {str(e)}")

def main():
    log_message("=" * 60)
    log_message("Starting cooler availability check")
    
    available_sites = {}
    for site_name, url in URLS.items():
        if check_availability(site_name, url):
            available_sites[site_name] = url
    
    if available_sites:
        log_message("✓ COOLERS AVAILABLE!")
        subject = "🔥 Cooler Available Alert!"
        body = "Coolers are now available on the following sites:\n\n"
        for site, url in available_sites.items():
            body += f"{site}:\n{url}\n\n"
        log_message("Sending alert email...")
        send_email(subject, body)
    else:
        log_message("✗ No coolers available yet.")
    
    log_message("Check complete")
    log_message("=" * 60)

if __name__ == "__main__":
    main()