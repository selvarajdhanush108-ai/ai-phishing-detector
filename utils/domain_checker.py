import whois
from datetime import datetime

def get_domain_age(domain):

    try:

        info = whois.whois(domain)

        creation = info.creation_date

        if isinstance(creation, list):
            creation = creation[0]

        age = (datetime.now() - creation).days

        return age

    except:
        return 0