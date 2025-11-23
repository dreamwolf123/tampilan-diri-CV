from twilio.rest import Client

# Dapatkan detail Twilio dan Twilio WhatsApp sandbox
account_sid = 'YOUR_TWILIO_ACCOUNT_SID'
auth_token = 'YOUR_TWILIO_AUTH_TOKEN'
client = Client(account_sid, auth_token)

def send_whatsapp_message(message):
    message = client.messages.create(
                                    body=message,
                                    from_='whatsapp:+14155238886',
                                    to='whatsapp:+6281315091163'
                                )

def send_email(subject, email_address):
    import smtplib
    import os

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(os.environ.get('YOUR_EMAIL_ADDRESS'), os.environ.get('YOUR_EMAIL_PASSWORD'))

        message = 'Subject: {}\n\n{}'.format(subject, email_address)
        server.sendmail(os.environ.get('YOUR_EMAIL_ADDRESS'), 'advanbaru735@gmail.com', message)
        server.quit()
    except Exception as e:
        print(str(e))

# Buat fungsi utama
def send_message(full_name, mobile_number, your_message, email_address, email_subject):
    message = '{} ({}) : {}'.format(full_name, mobile_number, your_message)
    send_whatsapp_message(message)
    send_email(email_subject, message)

send_message('Full Name', 'Mobile Number', 'Your Message', 'Email Address', 'Email Subject')