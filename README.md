Automated Daily Summary Email
This project is a Python script that automatically fetches the current weather forecast and a top news headline for a specified location and sends them as a formatted summary to your email address.

This script was created as part of my #30DaysOfCode challenge (Day 17) to practice automation, working with APIs, and handling credentials securely.

Features
Daily Weather: Fetches the current temperature and conditions from the OpenWeatherMap API.

Top News Headline: Retrieves the latest top headline for a specific country from the NewsAPI.

Automated Email: Connects to an SMTP server (configured for Gmail) to send the summary email.

Secure Configuration: All sensitive information (API keys, email credentials) is managed securely using environment variables and is not hard-coded in the script.

Customizable: Easily change the target city, country, and email recipients by modifying the configuration variables.

Getting Started
Follow these instructions to get a copy of the project up and running on your local machine.

Prerequisites
Python 3.7 or higher

pip (Python package installer)

Installation & Setup
Clone the repository:

git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name

Install dependencies:
This project uses a requirements.txt file to manage its dependencies.

pip install -r requirements.txt

Create the environment file:
Create a file named .env in the root of your project directory. This file will store your secret keys and credentials. Copy the contents of .env.example into your new .env file.



Get API Keys and Credentials:Weather API Key: Sign up for a free account at OpenWeatherMap to get an API key.

News API Key: Sign up for a free account at NewsAPI.org to get an API key.

Email App Password: If you are using Gmail, you must generate a 16-digit App Password. You cannot use your regular Google password.

Enable 2-Step Verification on your Google Account.

Go to Google Account App Passwords to generate one.

Update your .env file:
Open the .env file and replace the placeholder values with your actual keys and credentials.

# .env file
EMAIL_PASSWORD="your_16_digit_app_password"
WEATHER_API_KEY="your_openweathermap_api_key"
NEWS_API_KEY="your_newsapi_key"

Usage
Once the setup is complete, you can run the script from your terminal:

python daily_summary.py

The script will fetch the latest data, print its status in the terminal, and send the summary email.

Configuration
You can easily customize the script by changing the following variables at the top of the daily_summary.py file:

SENDER_EMAIL: Your email address.

RECEIVER_EMAIL: The email address where the summary will be sent.

WEATHER_CITY: The city for the weather forecast.

NEWS_COUNTRY: The two-letter country code for news headlines (e.g., us, in, gb).

Automation
To run this script automatically every day, you can set up a scheduled task:

On macOS/Linux: Use cron.

On Windows: Use Task Scheduler.
