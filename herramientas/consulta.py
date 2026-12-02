import contextlib, io, json, os, re, shutil, sys
sys.path.insert(0, 'herramientas')
import libro as L

HECHO = os.path.join('.trabajo', 'hecho')
RX = r'cap-\d+[a-z]?'


def silencio(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


def firma():
    h = 5381
    for ch in open(__file__, encoding='utf-8').read():
        h = (h * 33 + ord(ch)) % 4294967296
    return h


def lista(nombre):
    if not nombre or nombre == '-':
        return None
    return bool(silencio(L.cmd_fase_lista, nombre)['lista'])


def notas_fran():
    n = 0
    for f in sorted((L.RAIZ / 'informes').glob('*.md')):
        t = L.leer(f)
        if f.name == 'notas-de-fran.md':
            bloques = [t]
        else:
            bloques = re.split(r'^##\s+Notas de Fran\s*$', t, flags=re.M)[1:]
            bloques = [re.split(r'^#{1,2}\s', b, flags=re.M)[0] for b in bloques]
        for b in bloques:
            for l in b.splitlines():
                s = l.strip()
                if s and not s.startswith('#') and not re.search('APLICAD', s, re.I):
                    n += 1
    return n


def marcas_ia(t):
    lineas = t.splitlines()
    for k, l in enumerate(lineas):
        if re.search(r'marcas de ia', l, re.I) and re.match(r'^\s*(#|\d+[.)]|\*\*|[-*]\s*\*\*)', l):
            n = 0
            for l2 in lineas[k + 1:]:
                s = l2.strip()
                if re.match(r'^#', s) or re.search(r'peores pasajes|^\W*muletillas|publicar|para las lecciones|^\W*ANCLAS', s, re.I):
                    break
                if re.match(r'^\|[\s:|-]+\|?$', s):
                    continue
                if re.match(r'^([-*+]|\d+[.)]|\|)\s*\S', s) and not re.search(r'^\W*(ninguna|ninguno)\W*$', s, re.I):
                    n += 1
            tabla = [l2 for l2 in lineas[k + 1:k + 3] if l2.strip().startswith('|')]
            return max(0, n - (1 if tabla else 0))
    return None


def campos(t):
    d = {}
    for k in ('BLOQUEANTES', 'CORREGIR', 'GRAVES', 'AJUSTA'):
        m = re.findall(r'^\W*(?:total\W*:?\s*)?' + k + r'\W*:\s*(\d+)', t, re.M | re.I)
        if m:
            d[k.lower()] = int(m[-1])
    m = re.findall(r'^\W*ANCLAS\W*:\s*5\s*=\s*(\d+)', t, re.M | re.I)
    if m:
        d['ancla5'] = int(m[-1])
    m = re.findall(r'^\W*PUNTAJES\W*:(.*)$', t, re.M)
    if m:
        p = dict((a, int(b)) for a, b in re.findall(r'(\w+)\s*=\s*(\d+)', m[-1]))
        if p:
            d['puntajes'] = p
    m = re.findall(r'^\W*VEREDICTO\W*:\s*(\w+)', t, re.M)
    if m:
        d['veredicto'] = m[-1].upper()
    m = re.findall(r'^\W*ELEGIDA\W*:\s*(?:alternativa\s*)?(\d+)', t, re.M | re.I)
    if m:
        d['elegida'] = int(m[-1])
    m = re.findall(r'^\W*GANADOR\W*:\s*v(\d+)', t, re.M)
    if m:
        d['ganador'] = int(m[-1])
    m = re.findall(r'^\W*MARGEN\W*:\s*(\S+)', t, re.M)
    if m:
        d['margen'] = m[-1]
    m = re.findall(r'^\W*LE[I\u00cd]DOS\W*:', t, re.M | re.I)
    d['leidos'] = len(m)
    n = marcas_ia(t)
    if n is not None:
        d['marcas_ia'] = n
    return d


def c_informes(specs):
    res = {}
    for s in specs:
        ruta, _, texto = s.partition('::')
        if not (os.path.isfile(ruta) and os.path.getsize(ruta) > 0):
            res[ruta] = {'existe': False}
            continue
        d = campos(L.leer(ruta))
        d['existe'] = True
        if texto:
            try:
                c = silencio(L.cmd_citas, ruta, texto)
                d['citas'] = {'total': c['total'], 'proporcion': c['proporcion'], 'faltan': [x[:60] for x in c['faltan'][:3]]}
            except L.Fallo as e:
                d['citas'] = {'error': str(e)}
        res[ruta] = d
    return res


def info(i, orden):
    c = L.carpetas().get(i)
    r = {'carpeta': c}
    if not c:
        return r
    vs = L.versiones(i)
    mejor = L.mejor_version(i) if vs else None
    ficha = L.ruta_ficha(i).exists()
    aud = os.path.join('informes', 'auditoria-fuentes-%s.md' % i)
    r.update({
        'cerrado': L.no_vacio(L.ruta_canon(i)), 'versiones': vs, 'mejor': mejor,
        'palabras': L.contar_palabras(L.leer(L.ruta_version(i, mejor))) if mejor else 0,
        'objetivo': L.objetivo(i), 'ficha': ficha, 'faltan': L.ficha_faltan(i) if ficha else [],
        'dossier': L.no_vacio(L.RAIZ / 'dossiers' / (i + '.md')),
        'auditoria': os.path.isfile(aud) and os.path.getsize(aud) > 0,
        'problemas': (L.RAIZ / 'borradores' / c / (i + '-problemas.md')).exists(),
        'cierre_falta': [p for p in L.PASOS_CIERRE if not L.paso_hecho(i, p)],
        'pendientes': bool(L.pendientes_de(i)),
    })
    return r


def perdidas(i, texto):
    try:
        filas, col_p, col_s, col_pago, col_e, col_a = L.filas_ledger()
    except L.Fallo:
        return []
    canon = L.ruta_canon(i)
    if not (col_s and col_a and canon.exists()):
        return []
    antes, ahora, res = L.normalizar(L.leer(canon)), L.normalizar(texto), []
    for fl in filas:
        if not any(f == i for _, f in L.fuentes_de_siembra(fl.get(col_s, ''))):
            continue
        for a in L.anclas_de(fl.get(col_a, '')):
            if L.esta_en(a, antes) and not L.esta_en(a, ahora):
                res.append({'promesa': L.id_promesa(fl, col_p), 'ancla': a[:120]})
    return res


def pendientes():
    f = L.RAIZ / 'informes' / 'pendientes.md'
    por_id, sin_id = {}, []
    if f.exists():
        for l in L.leer(f).splitlines():
            s = l.strip()
            if not s.startswith(('-', '*', '|')) or re.search(r'RESUELT|~~', s, re.I) or re.match(r'^\|[\s:|-]+\|?$', s):
                continue
            m = re.search(RX, s)
            if m:
                por_id.setdefault(m.group(0), []).append(s[:300])
            else:
                sin_id.append(s[:300])
    return {'por_id': por_id, 'sin_id': sin_id}


def main(a):
    cmd, r = a[0], a[1:]
    if cmd == 'inicio':
        os.makedirs(HECHO, exist_ok=True)
        return {'firma': firma(), 'previa': lista(r[0]), 'propia': lista(r[1]), 'notas_fran': notas_fran(),
                'hechos': sorted(os.listdir(HECHO))}
    if cmd == 'marcar':
        os.makedirs(HECHO, exist_ok=True)
        for n in r:
            open(os.path.join(HECHO, n), 'w').write('hecho\n')
        return {'ok': True}
    if cmd == 'informes':
        return c_informes(r)
    if cmd == 'capitulos':
        orden = L.orden()
        return dict((i, info(i, orden)) for i in r)
    if cmd == 'parte':
        orden = L.orden()
        ids = silencio(L.cmd_ids, r[0])['ids']
        return {'ids': ids, 'info': dict((i, info(i, orden)) for i in ids)}
    if cmd == 'alertas':
        try:
            m = silencio(L.cmd_metricas, r[0])
        except L.Fallo:
            return {'alertas': []}
        return {'alertas': m.get('alertas', []), 'palabras': m.get('palabras'), 'objetivo': m.get('objetivo')}
    if cmd == 'cambio':
        i, va, vb = r[0], int(r[1].lstrip('v')), int(r[2].lstrip('v'))
        a_, b_ = L.leer_version(i, va), L.leer_version(i, vb)
        cam = L.ruta_version(i, vb).with_name('%s-v%d-cambios.md' % (i, vb))
        res = {'cambiado': round(L.proporcion_cambiada(a_, b_), 3), 'palabras_antes': L.contar_palabras(a_),
               'palabras_despues': L.contar_palabras(b_),
               'justificada': cam.exists() and bool(re.search(r'REESCRITURA JUSTIFICADA\s*:', L.leer(cam)))}
        if '--siembras' in r:
            res['perdidas'] = perdidas(i, b_)
        return res
    if cmd == 'siembras-version':
        return {'perdidas': perdidas(r[0], L.leer_version(r[0], int(r[1].lstrip('v'))))}
    if cmd == 'plan':
        f = L.RAIZ / r[0]
        if not f.exists():
            raise L.Fallo('No existe %s.' % r[0])
        items, vistos = [], set()
        for l in L.leer(f).splitlines():
            m = re.match(r'^\W*(\d+)[.)]\W*(' + RX + r')\b[^\n]*?\b(prosa|trama|nuevo|corte)\b', l, re.I)
            if not m:
                continue
            n = int(m.group(1))
            if n in vistos:
                raise L.Fallo('El cambio %d aparece dos veces en %s.' % (n, r[0]))
            vistos.add(n)
            p = re.search(r'\b(ALTA|MEDIA|BAJA)\b', l)
            items.append({'n': n, 'id': m.group(2), 'tipo': m.group(3).lower(), 'prioridad': p.group(1) if p else None})
        return {'items': sorted(items, key=lambda x: x['n'])}
    if cmd == 'pendientes':
        return pendientes()
    if cmd == 'pendiente':
        f = L.RAIZ / 'informes' / 'pendientes.md'
        if not f.exists():
            L.escribir(f, '# Pendientes\n\nUna l\u00ednea por bloqueante abierto al cerrar un cap\u00edtulo (cerrado-con-pendientes). '
                          'Se marca RESUELTO al resolverse.\n\n')
        with f.open('a', encoding='utf-8') as h:
            h.write('- %s: %s\n' % (r[0], re.sub(r'\s+', ' ', ' '.join(r[1:])).strip()))
        return {'ok': True}
    if cmd == 'resolver':
        f = L.RAIZ / 'informes' / 'pendientes.md'
        if not f.exists():
            return {'resueltas': 0}
        n, out = 0, []
        for l in L.leer(f).splitlines():
            if re.search(r'\b' + re.escape(r[0]) + r'\b', l) and (len(r) < 2 or r[1] in l) and l.strip().startswith(('-', '*')) and not re.search(r'RESUELT|~~', l, re.I):
                l, n = l + ' \u00b7 RESUELTO', n + 1
            out.append(l)
        L.escribir(f, '\n'.join(out) + '\n')
        return {'resueltas': n}
    if cmd == 'ultimos':
        i = r[0]
        d = L.RAIZ / 'borradores' / L.carpeta(i)
        res = {'mejor': L.mejor_version(i), 'carpeta': L.carpeta(i)}
        for k in ('mecanico', 'notas-editorial', 'notas-thriller', 'notas-literario', 'continuidad', 'hechos', 'estilo'):
            vs = []
            for f in d.glob('%s-v*-%s.md' % (i, k)):
                m = re.fullmatch(re.escape(i) + r'-v(\d+)-' + k + r'\.md', f.name)
                if m:
                    vs.append(int(m.group(1)))
            res[k] = L.rel(d / ('%s-v%d-%s.md' % (i, max(vs), k))) if vs else None
        if res['continuidad']:
            res['deriva'] = campos(L.leer(L.RAIZ / res['continuidad']))
            res['deriva']['ruta'] = res['continuidad']
        return res
    if cmd == 'menciones':
        orden, vistos = L.orden(), set()
        for p in r:
            if os.path.isfile(p):
                vistos.update(re.findall(RX, L.leer(p)))
        return {'ids': [i for i in orden if i in vistos]}
    if cmd == 'relevo':
        res = {}
        for parte in r[1:]:
            ids = silencio(L.cmd_ids, parte)['ids']
            res[parte] = silencio(L.cmd_verificar_relevo, r[0], parte)['faltan'] if os.path.isfile(r[0]) else ids
        return res
    if cmd == 'descartar':
        i, v = r[0], int(r[1].lstrip('v'))
        d = L.RAIZ / 'borradores' / L.carpeta(i)
        destino = L.RAIZ / '.thrash' / 'borradores' / L.carpeta(i)
        destino.mkdir(parents=True, exist_ok=True)
        movidos = []
        for f in [d / ('%s-v%d.md' % (i, v))] + sorted(d.glob('%s-v%d-*.md' % (i, v))):
            if f.exists():
                t, k = destino / f.name, 1
                while t.exists():
                    t, k = destino / ('%s.%d' % (f.name, k)), k + 1
                shutil.move(str(f), str(t))
                movidos.append(L.rel(t))
        return {'movidos': movidos}
    raise L.Fallo('Subcomando desconocido: %s' % cmd)


if __name__ == '__main__':
    try:
        res = main(sys.argv[1:])
    except Exception as e:
        print('JSON: ' + json.dumps({'error': '%s: %s' % (type(e).__name__, e)}, ensure_ascii=False))
        sys.exit(1)
    print('JSON: ' + json.dumps(res, ensure_ascii=False, separators=(',', ':')))
