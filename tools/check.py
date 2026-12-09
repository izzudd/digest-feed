import json, sys

d = json.load(open(sys.argv[1]))
secs = d['sections']
n = sum(len(s['articles']) for s in secs)
words = 0
for s in secs:
    for a in s['articles']:
        words += sum(len(p.split()) for p in a['body'])
print('sections', len(secs), 'items', n, 'body words', words)
print('headline:', d['headline'])
for s in secs:
    print(' ', s['name'], len(s['articles']))
    for a in s['articles']:
        print('    %-70s %s' % (a['title'][:70], sum(len(p.split()) for p in a['body'])))
        assert a['url'].startswith('http'), a['url']
        for p in a['body']:
            assert 'http' not in p
            assert not p.strip().startswith('-')
