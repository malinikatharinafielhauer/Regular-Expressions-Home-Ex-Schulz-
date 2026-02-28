import re

text = ""
for file in ["/mnt/nvme/home/mlt_ml2/corpus_de-de.txt", "/mnt/nvme/home/mlt_ml2/corpus_en-us.txt", "/mnt/nvme/home/mlt_ml2/corpus_fr-fr.txt", "/mnt/nvme/home/mlt_ml2/corpus_ua-ua.txt"]:
    with open(file, "r", encoding="utf-8") as f:
        text += f.read() + "\n"

#patterns currency 
currency_pattern = r"[\$€]\d+[,.]?\d+[,.]?\d*"
matches = re.findall(currency_pattern, text)
print("Currencies:", matches)

#patterns dates: 
dates_pattern = r"\d{2}[/\-.]\d{2}[/\-.]\d{4}|\d{4}[/\-.]\d{2}[/\-.]\d{2}"
matches = re.findall(dates_pattern, text)
print("Dates:", matches)

#patterns time
time_pattern = r"\d{2}[:]\d{2}"
matches = re.findall(time_pattern,text)
print("Time:", matches)


#pattern phone numbers: 
telephone_pattern = r"[+]\d[-]\d{3}[-]\d{3}[-]\d{4}"
matches = re.findall(telephone_pattern,text)
print("Phonenumber", matches)

#email adress
e_mail_pattern = r"[a-z._]+[.][a-z]+[@][a-z]+[.][a-z]+"
matches = re.findall(e_mail_pattern,text)
print("email:",matches)

#id_numbers, Invoice_IDs 

order_pattern = r"[A-Z]{3}[-]\d+"
matches = re.findall(order_pattern,text)
print("Ordernumber, id and invoice", matches)