import os
import smtplib
import ssl
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# --- CONFIGURATION ---
# Email Configuration
SENDER_EMAIL = "leelabhaskar2005@gmail.com"  # Your email address
RECEIVER_EMAIL = "leelabhaskarmeka@gmail.com"  # The recipient's email
# IMPORTANT: For security, set your email password as an environment variable.
# On Linux/macOS: export EMAIL_PASSWORD="your_password"
# On Windows: set EMAIL_PASSWORD="your_password"
# For Gmail, you'll need to generate an "App Password".
SENDER_PASSWORD = os.getenv("EMAIL_PASSWORD")
SMTP_SERVER = "smtp.gmail.com"  # For Gmail
SMTP_PORT = 465  # For SSL

# API Configuration
WEATHER_API_KEY = "35db1fc5d09d093fdd2a150decb1614c"  # Your OpenWeatherMap API key
NEWS_API_KEY = "e0f0e2b6c63b4fc3a5337e6d0b1da67c"      # Your NewsAPI.org API key
WEATHER_CITY = "Giddalur" # The city for the weather forecast
NEWS_COUNTRY = "in" # The country for news headlines (e.g., 'us', 'gb', 'in')

def get_weather_forecast():
    """Fetches the weather forecast from OpenWeatherMap API."""
    # Docs: https://openweathermap.org/current
    url = f"http://api.openweathermap.org/data/2.5/weather?q={WEATHER_CITY}&appid={WEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        data = response.json()
        
        # Extract relevant weather information
        description = data['weather'][0]['description'].capitalize()
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        
        return f"Currently {temp}°C ({description}). Feels like {feels_like}°C."
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather: {e}")
        return "Could not retrieve weather forecast."
    except KeyError:
        return "Could not parse weather data. Check API response format."


def get_news_headline():
    """Fetches a top news headline from NewsAPI.org."""
    # Docs: https://newsapi.org/docs/endpoints/top-headlines
    url = f"https://newsapi.org/v2/top-headlines?country={NEWS_COUNTRY}&apiKey={NEWS_API_KEY}&pageSize=1"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if data['articles']:
            article = data['articles'][0]
            title = article['title']
            source = article['source']['name']
            return f'"{title}" (Source: {source})'
        else:
            return "No top news headline found."
            
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news: {e}")
        return "Could not retrieve news headline."
    except KeyError:
        return "Could not parse news data. Check API response format."


def send_email(subject, body):
    """Connects to the SMTP server and sends the email."""
    if not SENDER_PASSWORD:
        print("Error: EMAIL_PASSWORD environment variable not set.")
        return

    # Create the email message
    message = MIMEMultipart()
    message["From"] = SENDER_EMAIL
    message["To"] = RECEIVER_EMAIL
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))

    # Create a secure SSL context
    context = ssl.create_default_context()

    print("Connecting to SMTP server...")
    try:
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
            print("Logging in...")
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            print("Sending email...")
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.as_string())
            print("Email sent successfully!")
    except smtplib.SMTPAuthenticationError:
        print("Login failed. Check your email/password or 'App Password' for Gmail.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    # --- Main Execution ---
    print("Fetching daily summary data...")
    weather_info = get_weather_forecast()
    news_headline = get_news_headline()

    # --- Assemble Email Content ---
    email_subject = f"Your Daily Summary for {WEATHER_CITY}"
    email_body = f"""
Hello,

Here is your daily summary:

- Weather: {weather_info}

- Top Headline: {news_headline}

Have a great day!
    """

    # --- Send the Email ---
    send_email(email_subject, email_body.strip())
