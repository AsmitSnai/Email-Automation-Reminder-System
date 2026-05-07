import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_bulk_emails(dataframe, template, subject, dry_run=True):
    sender_email = os.getenv("EMAIL_ADDRESS")
    sender_password = os.getenv("EMAIL_APP_PASSWORD")
    
    logs = []
    success_count = 0
    fail_count = 0

    # Setup SMTP session if not a dry run
    server = None
    if not dry_run:
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, sender_password)
        except Exception as e:
            return {"error": f"Failed to connect to email server: {e}"}

    for index, row in dataframe.iterrows():
        try:
            # Personalize template
            recipient_name = row.get("Name", "User")
            recipient_email = row.get("Email", "")
            personalized_msg = template.replace("{Name}", str(recipient_name))

            if dry_run:
                status = "Dry Run Success"
                success_count += 1
            else:
                # Create secure email message
                msg = MIMEMultipart()
                msg["From"] = sender_email
                msg["To"] = recipient_email
                msg["Subject"] = subject
                msg.attach(MIMEText(personalized_msg, "plain"))

                # Send
                server.send_message(msg)
                status = "Sent"
                success_count += 1

        except Exception as e:
            status = f"Failed: {str(e)}"
            fail_count += 1

        logs.append({
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Name": recipient_name,
            "Email": recipient_email,
            "Status": status
        })

    if server:
        server.quit()

    # Save logs to CSV
    log_df = pd.DataFrame(logs)
    os.makedirs("logs", exist_ok=True)
    filename = f"logs/campaign_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    log_df.to_csv(filename, index=False)

    return {
        "success_count": success_count,
        "fail_count": fail_count,
        "log_file": filename,
        "logs": log_df
    }