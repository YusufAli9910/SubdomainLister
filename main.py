import requests

target_url = "google.com"

# strip ---> bosluk ve diger bos seylerden kurtulmak icin.
with open ("subdomainlist.txt", "r") as subdomain_list:
    for word in subdomain_list:
        try:
            word1 = word.strip()
            url = "https://" + word1 + "." + target_url
            response = requests.get(url)
            print(url)
        except:
            print("Something went wrong in this url--->", url)
            pass

