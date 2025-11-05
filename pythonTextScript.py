import smtplib

server = smtplib.SMTP( "smtp.gmail.com", 587 )
server.starttls()

#below password should be from Google Account > Security > App Passwords NOT the password for your google account
server.login( 'aras38baby@gmail.com', 'wpwj rzgz koew taso')
from_mail = 'aras38baby@gmail.com'

#will need to look up the email for each carrier
# https://help.inteliquent.com/sending-emails-to-sms-or-mms
#below is for a Sprint phone number

to = 'aras38baby@vtext.com'
body = '<ALARM>'
message = ("From: %s\r\n" % from_mail + "To: %s\r\n" % to + "Subject: %s\r\n" % '' + "\r\n" + body)
server.sendmail(from_mail, to, message)
print("ran")