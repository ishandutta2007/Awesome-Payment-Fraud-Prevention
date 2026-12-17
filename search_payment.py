import urllib.request
import json

# Search for payment fraud specific repos
data = urllib.request.urlopen('https://api.github.com/search/repositories?q=payment+fraud+language:python+stars:>50&sort=stars&order=desc&per_page=15').read().decode()
d = json.loads(data)
for item in d['items']:
    print(item['full_name'], item['stargazers_count'], item['description'][:80])