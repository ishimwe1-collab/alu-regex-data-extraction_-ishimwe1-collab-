import re
import json

with open("input/raw-text.txt", "r") as file:
    text = file.read()

email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(email_pattern, text)

valid_domains = [
    "@alueducation.com",
    "@alumni.alueducation.com",
    "@si.alueducation.com"
]

emails = [
    email for email in emails
    if any(email.endswith(domain) for domain in valid_domains)
]

card_pattern = r"\b(?:\d{4}[- ]?){3}\d{4}\b"
cards = re.findall(card_pattern, text)

masked_cards = []
for card in cards:
    clean = re.sub(r"[- ]", "", card)
    masked_cards.append("****-****-****-" + clean[-4:])

phone_pattern = r"\+?\d[\d\s()-]{7,}\d"
phone_numbers = re.findall(phone_pattern, text)

phone_numbers = [
    p for p in phone_numbers
    if "2026" not in p
    and len(re.sub(r"\D", "", p)) >= 8
]

url_pattern = r"https?://[^\s\"'>]+"
urls = re.findall(url_pattern, text)

urls = [
    u.split('"')[0].split("'")[0]
    for u in urls
    if u.startswith("http")
]

suspicious = []

if "<script>" in text.lower():
    suspicious.append("script tag detected")

if "drop table" in text.lower():
    suspicious.append("sql injection attempt detected")

if "--" in text:
    suspicious.append("sql comment injection detected")

result = {
    "emails": emails,
    "credit_cards": masked_cards,
    "phone_numbers": phone_numbers,
    "urls": urls,
    "suspicious": suspicious
}

with open("output/sample-output.json", "w") as f:
    json.dump(result, f, indent=4)

print("JSON file created successfully")
