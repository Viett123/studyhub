"""Reads an Anki .apkg and writes its cards as JSON.  python3 -I read_deck.py deck.apkg out_folder"""
import json, os, re, sqlite3, sys, tempfile, zipfile
apkg, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
with zipfile.ZipFile(apkg) as z, tempfile.TemporaryDirectory() as t:
    names = z.namelist(); db = 'collection.anki21' if 'collection.anki21' in names else 'collection.anki2'
    p = os.path.join(t, 'c.db'); open(p, 'wb').write(z.read(db)); c = sqlite3.connect(p)
    decks = {int(k): v['name'] for k, v in json.loads(c.execute('select decks from col').fetchone()[0]).items()}
    rows = c.execute('select n.flds, n.tags, c.did from notes n join cards c on c.nid = n.id order by c.did, c.due').fetchall()
    cards = []
    for f, tags, did in rows:
        q, b = f.split('\x1f')[:2]; m = re.search(r'autobot:v\d+:[\w-]+:([\w.-]+)', q)
        cards.append({'id': m.group(1), 'q': re.sub(r'<!--.*?-->', '', q), 'b': b, 'tags': tags.split(), 'deck': decks[did]})
    for k, n in json.loads(z.read('media')).items():
        if re.fullmatch(r'[\w.-]+\.(png|jpg|jpeg|gif|svg|webp)', n): open(os.path.join(out, n), 'wb').write(z.read(k))
    json.dump(cards, open(os.path.join(out, 'cards.json'), 'w'))
    print(len(cards), 'cards')
