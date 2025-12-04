import requests


def make_request(url):
    try:
        return requests.get(url)
    except requests.exceptions.ConnectionError:
        pass

target_input = "google.com"

with open("subdomainlist.txt", "r") as subdomain_list:
    for word in subdomain_list:
        word2 = word.strip()
        url = "http://" + word2 + "." + target_input
        response = make_request(url)
        if response:
            print("Found subdomain ---> " + url)




