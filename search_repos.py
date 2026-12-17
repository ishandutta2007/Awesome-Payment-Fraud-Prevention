import urllib.request
import json

data = urllib.request.urlopen('https://api.github.com/search/repositories?q=fraud+detection+language:python+stars:>100&sort=stars&order=desc&per_page=15').read().decode()
d = json.loads(data)
for item in d['items']:
    print(item['full_name'], item['stargazers_count'], item['description'][:80])