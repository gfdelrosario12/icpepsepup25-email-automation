import smtplib
import pandas as pd
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from dotenv import load_dotenv
import os, time

# === LOAD ENVIRONMENT VARIABLES ===
load_dotenv()
sender_email = os.getenv("SENDER_EMAIL")
app_password = os.getenv("APP_PASSWORD")
subject = "Are You Ready to Engineer Tomorrow? 🚀"

# === CC LIST ===
cc_list = ["glidedelrosario2022@gmail.com"]

# === READ RECIPIENTS FROM CSV ===
recipients = pd.read_csv("data.csv")
# Normalize headers: lowercase + replace spaces with underscores
recipients.columns = recipients.columns.str.lower().str.replace(' ', '_')

# === LOAD HTML TEMPLATE ===
with open("template.html", "r", encoding="utf-8") as f:
    html_template = f.read()

# === SEND EMAILS ===
total = len(recipients)

for idx, row in enumerate(recipients.itertuples(index=False), start=1):
    try:
        personalized_html = (
            html_template.replace("{recipient}", str(row.first_name))
                         .replace("{Position}", str(row.position))
                         .replace("{Committee}", str(row.committee))
                         .replace("{gc_link}", str(row.gc_link))
        )

        # Compose the email
        msg = MIMEMultipart()
        msg["Subject"] = subject
        msg["From"] = formataddr(("Gladwin Ferdz Del Rosario (ICPEP SE - PUP Manila President)", sender_email))
        msg["To"] = row.email
        msg["Cc"] = ", ".join(cc_list)
        msg.attach(MIMEText(personalized_html, "html"))

        # Send the email
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            all_recipients = [row.email] + cc_list
            server.sendmail(sender_email, all_recipients, msg.as_string())

        print(f"✅ ({idx}/{total}) Email sent to {row.first_name} ({row.email})")
        time.sleep(2)  # small delay to avoid rate limits

    except Exception as e:
        print(f"❌ ({idx}/{total}) Failed for {row.email}: {e}")