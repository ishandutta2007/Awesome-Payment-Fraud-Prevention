import urllib.request
import json

# Search for credit card fraud repos
data = urllib.request.urlopen('https://api.github.com/search/repositories?q=credit+card+fraud+language:python+stars:>50&sort=stars&order=desc&per_page=15').read().decode()
d = json.loads(data)
for item in d['items']:
    desc = item['description'] or ''
    print(item['full_name'], item['stargazers_count'], desc[:80])