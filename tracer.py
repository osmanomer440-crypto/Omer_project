import phonenumbers
from phonenumbers import geocoder
import time, random

def start_phone_tracer(target):
    print("[+] PhoneTracer v2.1 - OSINT")
    print(f"[*] Target: {target}")
    print("[*] Initiating trace...")

    p = phonenumbers.parse(target)
    r = geocoder.description_for_number(p, "en")

    print(f"[+] Location: {r}")
    print("[+] Trace complete")

# شغّل الفنكشن
start_phone_tracer("+20 1500546950")




