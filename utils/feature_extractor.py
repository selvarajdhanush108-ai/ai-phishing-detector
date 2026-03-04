import re
import tldextract

def extract_features(url):

    features = {}

    features["url_length"] = len(url)

    features["has_ip"] = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0

    features["dot_count"] = url.count('.')

    features["hyphen_count"] = url.count('-')

    features["has_https"] = 1 if url.startswith("https") else 0

    suspicious_words = ["login","secure","verify","update","bank","account"]

    features["suspicious_words"] = 1 if any(word in url for word in suspicious_words) else 0

    domain = tldextract.extract(url)

    features["subdomain_length"] = len(domain.subdomain)

    return features