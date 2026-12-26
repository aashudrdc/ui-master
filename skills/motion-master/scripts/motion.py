#!/usr/bin/env python3
"""Motion Master helper.
  motion.py list                    every effect, 3D scene and shader, with what it is for
  motion.py add PROJECT [names]     copy the engine into PROJECT/motion and print the lines to paste.
                                    With names (tilt count town ...) only the needed libraries are copied
  motion.py new PROJECT             a full ready animated site to edit (the ALL2ALL template)
  motion.py wire PROJECT a.html ... put the engine and the plan made by plan.js into HTML pages (safe to repeat)
  motion.py count                   how many animations there are, family by family
  motion.py catalog PROJECT         page to browse and pick from all the thousands of combinations
  motion.py sliders PROJECT         all sliders live, to let the owner choose; also sample pictures
  motion.py model FILE.glb          size, triangles, textures, animations, part names, and how to shrink it
  motion.py products PROJECT        a page with three products to turn, zoom and recolour
  motion.py gallery PROJECT         the live gallery of everything, to let the owner choose by touching"""
import json, os, re, shutil, struct, subprocess, sys

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(B, 'assets')
FX = {  # name: (use, libraries)
    'lines': ('professional headings rise line by line', 'SplitText'),
    'words': ('friendly short lines', 'SplitText'),
    'chars': ('big playful headline, once per page', 'SplitText'),
    'fill': ('a statement lights up word by word with scroll', 'SplitText'),
    'scramble': ('tech or security words', 'ScrambleTextPlugin'),
    'weight': ('letters thicken near the pointer, variable font only', 'SplitText'),
    'marker': ('<mark> gets a hand-drawn stroke', 'DrawSVGPlugin'),
    'swap': ('one word changes: children <span>', ''),
    'count': ('real numbers count up', ''),
    'rise': ('default entrance', ''),
    'pop': ('badges and small objects', ''),
    'open': ('a picture opens from its middle', ''),
    'fold': ('a card stands up', ''),
    'group': ('children enter one after another', ''),
    'layers': ('depth: children with data-depth from -2 (far) to 1 (near)', ''),
    'marquee': ('moving band that follows scroll speed', ''),
    'track': ('sideways story, native swipe on phones; data-mo-pin=".section" holds the whole section', ''),
    'stack': ('cards pile up', ''),
    'scene': ('tall section with a sticky child; data-step parts switch on, --p is progress', ''),
    'through': ('zoom through a [data-hole]', ''),
    'sweep': ('a section grows to full width', ''),
    'draw': ('line drawings draw themselves; data-mo-scrub ties it to scroll', 'DrawSVGPlugin'),
    'morph': ('one path turns into others: data-mo-to="path|path"', 'MorphSVGPlugin'),
    'ride': ('an object travels a path: data-path, data-rider, data-trace', 'MotionPathPlugin DrawSVGPlugin'),
    'walker': ('a walking person: el.moWalk(d), el.moWave(1), data-mo-auto', ''),
    'lottie': ('data-mo-icon=web|app|shop|ai|video|ads or data-mo-src=file.json; -hover, -loop, -scrub', 'lottie_light'),
    'tilt': ('card leans, [data-lift] parts rise', ''),
    'foil': ('rainbow foil, use with tilt', ''),
    'magnet': ('button leans to the pointer, desktop only', ''),
    'press': ('springy press for every button', ''),
    'cursor': ('dot that speaks: data-say="View", put on body, desktop only', ''),
    'spot': ('--sx --sy follow the pointer for your own CSS', ''),
    'field': ('dots that move aside', ''),
    'throw': ('drag and throw [data-throw]', 'Draggable InertiaPlugin'),
    'lens': ('a glass drop over colour', ''),
    'burst': ('confetti for one real success', ''),
    'send': ('button: spinner then tick. await el.moSend(promise)', 'DrawSVGPlugin'),
    'sort': ('filter: [data-show] buttons, [data-list] items with data-kind', 'Flip'),
    'grow': ('a [data-card] opens in place', 'Flip'),
    'reveal-circle': ('theme or view opens as a circle; MO.swap(change, event)', ''),
    'neon': ('neon sign, dark ground only', ''),
}
D3 = {
    'assemble': 'floating parts become a web page while scrolling: hero',
    'toys': 'soft toys that bump and jump',
    'explode': 'a phone opens into layers with scroll',
    'town': 'small working town, drag to turn: local, travel, delivery',
    'dots': 'thousands of dots: data-3d-shapes="text:NAME|globe|heart|ring|wave|helix"',
    'ring': 'picture cards on a wheel: <img> children',
    'holo': 'iridescent knot, dark ground',
    'model': 'your own .glb: data-3d-src. An animation inside it: data-3d-play="Open" data-3d-play-by="scroll|tap|loop"',
    'product': 'shop viewer: turn, zoom, keyboard, points to tap, colours, see it in the room. references/shop.md',
}
GL = {
    'fluid': 'flowing colour behind a hero or footer',
    'metal': 'liquid metal',
    'ripple': 'water on a photo: one <img>',
    'dissolve': 'photos melt into the next: two or more <img>',
}

SL = {  # data-slider="..." (slider.js). More in references/sliders.md
    'fullscreen': 'big pictures, inner picture moves slower', 'split': 'picture and text move opposite ways', 'fade': 'calmest hero',
    'video': 'only the front video plays', 'parallax': 'layers: <div data-layers><img data-depth=".1">...', 'text': 'huge one-word headings change letter by letter',
    'coverflow': 'big middle card, angled sides', 'cube': 'turning cube', 'flip': 'card turns over', 'ring': 'cards on a wheel, 5 or more',
    'creative': 'every slide enters its own way', 'panorama': 'curved wide screen', 'cards': 'pile of cards to swipe away',
    'portfolio': 'large work, neighbours peek in', 'product': 'thumbnails and zoom', 'testimonial': 'pile of quotes, waits as long as reading takes',
    'logos': 'endless band', 'blog': 'several cards with a progress bar', 'compare': 'before and after with a handle',
    'vertical': 'moves up, buttons at the side', 'drag': 'grab and throw', 'scroll': 'held section, scrolling changes the picture',
    'mouse': 'next picture peeks through a round window', 'thumbs': 'gallery with small pictures', 'loop': 'cards on an arc, endless', 'accordion': 'strips that open',
    'shutter': 'blinds', 'liquid': 'flows like water (WebGL)', 'glitch': 'digital jump (WebGL)', 'kenburns': 'slow camera', 'zoom': 'fly into the picture',
    'morph': 'opens as a flower', 'tiles': 'pieces turn over', 'wave': 'ripple from the middle (WebGL)',
}


def add(dst, names=()):
    m = os.path.join(dst, 'motion')
    mix = [n for n in names if ':' in n]  # text:rise/chars/... from mix.js
    sl = [n[7:] for n in names if n.startswith('slider:')] or ([] if names else list(SL))
    if [n for n in sl if n not in SL]:
        sys.exit('No such slider. There are: ' + ' '.join(SL))
    only_sl = bool(names) and all(n.startswith('slider:') for n in names)
    mix = [n for n in mix if not n.startswith('slider:')]
    names = [n for n in names if ':' not in n]
    bad = [n for n in names if n not in FX and n not in D3 and n not in GL]
    if bad:
        sys.exit('No such effect: ' + ', '.join(bad) + '. See: motion.py list')
    libs = ['gsap'] if only_sl else ['gsap', 'ScrollTrigger']
    if any(n.startswith('text:') for n in mix):
        libs.append('SplitText')
    for n in names or ([] if mix or only_sl else FX):
        libs += [l for l in FX.get(n, ('', ''))[1].split() if l not in libs]
    d3 = not (names or mix or only_sl) or any(n in D3 for n in names)
    gl = not (names or mix or only_sl) or any(n in GL for n in names)
    lo = 'lottie_light' in libs
    files = [f'vendor/{l}.min.js' for l in libs] + (['vendor/three.min.js'] if d3 else [])
    core = [] if only_sl else ['mix.js', 'motion.js']
    files += core + ['LICENCES.md'] + ['motion.css'] * (not only_sl)
    files += ['slider.js', 'slider.css', 'vendor/swiper-bundle.min.js', 'vendor/swiper-bundle.min.css'] if sl else []
    if d3 and (not names or 'product' in names):
        files.append('product.js')
    if d3 and (not names or {'product', 'model'} & set(names)):
        files += ['vendor/meshopt.min.js', 'vendor/draco-loader.min.js', 'vendor/draco/draco_wasm_wrapper.js', 'vendor/draco/draco_decoder.wasm']
    files += ['stage.js'] * d3 + ['shader.js'] * gl + ['lottie/icons.js'] * lo
    for f in files:
        os.makedirs(os.path.dirname(os.path.join(m, f)), exist_ok=True)
        shutil.copy(os.path.join(A, f), os.path.join(m, f))
    # three.min.js is not in the list to paste: stage.js brings it only when a scene comes near.
    return ([f'vendor/{l}.min.js' for l in libs] + ['lottie/icons.js'] * lo + core
            + ['stage.js'] * d3 + ['shader.js'] * gl + ['slider.js'] * bool(sl))


def template(name, dst):
    f = os.path.join(dst, 'index.html')
    if os.path.exists(f):
        sys.exit(f + ' already exists, choose an empty folder')
    add(dst)
    shutil.copy(os.path.join(A, 'clay.css'), os.path.join(dst, 'motion'))
    shutil.copytree(os.path.join(A, 'fonts'), os.path.join(dst, 'motion', 'fonts'), dirs_exist_ok=True)
    shutil.copytree(os.path.join(B, 'templates', 'all2all', 'img'), os.path.join(dst, 'img'), dirs_exist_ok=True)
    html = open(os.path.join(B, 'templates', name, 'index.html'), encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(html.replace('../../assets/', 'motion/').replace('../all2all/', ''))
    if name == 'sliders':
        shutil.copytree(os.path.join(B, 'templates', 'sliders', 'img'), os.path.join(dst, 'img'), dirs_exist_ok=True)
    print('ready', f)


def picture(b):
    """Width and height of a PNG, JPEG or WebP, from its first bytes."""
    if b[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', b[16:24])
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        if b[12:16] == b'VP8X':
            return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
        if b[12:16] == b'VP8L':
            n = int.from_bytes(b[21:25], 'little')
            return (n & 0x3fff) + 1, (n >> 14 & 0x3fff) + 1
        return struct.unpack('<HH', b[26:30])
    i = 2
    while b[:2] == b'\xff\xd8' and i + 9 < len(b):
        if b[i + 1] in (0xc0, 0xc1, 0xc2):
            h, w = struct.unpack('>HH', b[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack('>H', b[i + 2:i + 4])[0]
    return 0, 0


def model(path):
    raw = open(path, 'rb').read()
    if raw[:4] != b'glTF' or len(raw) < 20:
        sys.exit('Not a .glb file. Save it as "glTF Binary (.glb)" from the 3D program.')
    n = struct.unpack('<I', raw[12:16])[0]
    j = json.loads(raw[20:20 + n])
    data = raw[28 + n:]
    acc, used = j.get('accessors', []), j.get('extensionsUsed', [])
    tri = calls = 0
    meshes = [[acc[p['indices']]['count'] if 'indices' in p else acc[p['attributes']['POSITION']]['count'] for p in m['primitives'] if p.get('mode', 4) == 4] for m in j.get('meshes', [])]
    for d in j.get('nodes', []):
        if 'mesh' in d:
            tri += sum(meshes[d['mesh']]) // 3
            calls += len(meshes[d['mesh']])
    pics = []
    for im in j.get('images', []):
        v = j['bufferViews'][im['bufferView']] if 'bufferView' in im else None
        b = data[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']] if v else b''
        pics.append((im.get('name') or im.get('uri') or 'picture', *picture(b), len(b)))
    mb = len(raw) / 1048576
    print(f'{os.path.basename(path)}: {mb:.2f} MB, {tri:,} triangles, {calls} draw calls')
    print('packing:', ', '.join(x for x in used if 'draco' in x or 'meshopt' in x or 'basisu' in x) or 'none')
    for p in pics:
        print(f'texture {p[0]}: {p[1]} x {p[2]}, {p[3] / 1024:.0f} KB')
    for a in j.get('animations', []):
        t = max([acc[s['input']].get('max', [0])[0] for s in a['samplers']] or [0])
        print(f'animation "{a.get("name", "no name")}": {t:.1f} s')
    print('parts:', ', '.join(d['name'] for d in j.get('nodes', []) if d.get('name')) or 'no names. Name them in the 3D program to recolour or point at them')
    bad = []
    if mb > 1.5:
        bad.append(f'{mb:.1f} MB, aim under 1.5')
    if tri > 150000:
        bad.append(f'{tri:,} triangles, aim under 150,000')
    if calls > 100:
        bad.append(f'{calls} draw calls, aim under 100: join parts with the same material')
    if any(max(p[1], p[2]) > 1024 for p in pics):
        bad.append('a texture over 1024 pixels')
    if 'KHR_texture_basisu' in used:
        bad.append('KTX2 textures, which this engine cannot read: use WebP')
    for b in bad:
        print('TOO HEAVY FOR A PHONE:' if 'KTX2' not in b else 'CANNOT READ:', b)
    if bad:
        out = re.sub(r'\.glb$', '', path) + '-small.glb'
        print('Shrink it:\n  npx @gltf-transform/cli optimize "%s" "%s" --compress meshopt --texture-compress webp --texture-size 1024%s' % (path, out, ' --simplify-ratio %.2f' % max(.05, 150000 / tri) if tri > 150000 else ''))
    else:
        print('Fine for a phone.')


def wire(root, pages):
    js = add(root)
    for p in pages:
        f = os.path.join(root, p)
        html = open(f, encoding='utf-8').read()
        # Take out what an earlier run put in, then put it in fresh.
        html = re.sub(r'\n?<!-- motion -->.*?<!-- /motion -->', '', html, flags=re.S)
        up = '../' * p.replace('\\', '/').strip('/').count('/')
        has = 'data-slider' in html
        css = ['motion.css'] + ['slider.css'] * has
        head = '\n<!-- motion -->' + ''.join(f'<link rel="stylesheet" href="{up}motion/{c}">' for c in css) + '<!-- /motion -->'
        at = js.index('motion.js')
        use = js[:at] + ['plan.js'] + js[at:]
        page = '/' + p.replace('\\', '/').strip('./')
        tags = ''.join(f'<script src="{up}motion/{j}"' + (f' data-page="{page}"' if j == 'plan.js' else '') + '></script>' for j in use if has or j != 'slider.js')
        body = f'\n<!-- motion -->{tags}<!-- /motion -->'
        for tag, extra in (('</head>', head), ('</body>', body)):
            i = html.lower().rfind(tag)
            if i < 0:
                sys.exit(f'{p} has no {tag}: paste the tags from "motion.py add" into its layout file')
            html = html[:i].rstrip() + extra + '\n' + html[i:]
        open(f, 'w', encoding='utf-8').write(html)
        print('wired', p)
    if not os.path.exists(os.path.join(root, 'motion', 'plan.js')):
        print('motion/plan.js is missing: run plan.js')


a = sys.argv[1:]
if a[:1] == ['list']:
    for t, d in (('data-mo="..."  (motion.js)', {k: v[0] for k, v in FX.items()}),
                 ('data-3d="..."  (stage.js, heavy: one or two on a page)', D3),
                 ('data-gl="..."  (shader.js)', GL), ('data-slider="..."  (slider.js)', SL)):
        print('\n' + t)
        for k, v in d.items():
            print(f'  {k:14}{v}')
elif a[:1] == ['add'] and len(a) > 1:
    js = add(a[1], a[2:])
    for c in ['motion.css'] * ('motion.js' in js) + ['slider.css'] * ('slider.js' in js):
        print(f'<link rel="stylesheet" href="motion/{c}">')
    print('...before </body>:')
    for j in js:
        print(f'<script src="motion/{j}"></script>')
elif a[:1] == ['model'] and len(a) > 1:
    model(a[1])
elif a[:1] in (['new'], ['gallery'], ['products'], ['catalog'], ['sliders']) and len(a) > 1:
    template({'new': 'all2all'}.get(a[0], a[0]), a[1])
elif a[:1] == ['wire'] and len(a) > 2:
    wire(a[1], a[2:])
elif a[:1] == ['count']:
    n = json.loads(subprocess.check_output(['node', '-e', "globalThis.window=globalThis;require(process.argv[1]);console.log(JSON.stringify(Object.keys(MIX.families).map(f=>[f,MIX.total(f)])))", os.path.join(A, 'mix.js')]))
    own = len(FX) + len(D3) + len(GL) + len(SL)
    print('hand-made effects, scenes and sliders', own, *(f'\n{f}: {k}' for f, k in n), '\ntotal', own + sum(k for _, k in n))
else:
    print(__doc__)
