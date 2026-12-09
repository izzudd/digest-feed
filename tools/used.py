import json, glob, sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
files = sorted(glob.glob('issues/*.json'))[-n:]
for f in files:
    d = json.load(open(f))
    print('=' * 8, f.split('/')[-1], '|', d['headline'])
    for s in d['sections']:
        for a in s['articles']:
            print('  [%s] %s' % (s['name'], a['title'][:90]))
            print('      ' + a['url'])
