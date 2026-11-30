import base64, json, sys
src, out = sys.argv[1], sys.argv[2]
d = src.rsplit('/', 1)[0]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new, 1)
def data_uri(name):
    return 'data:image/webp;base64,' + base64.b64encode(open(f'{d}/{name}', 'rb').read()).decode()
csv = open(f'{d}/rules.csv', encoding='utf-8').read()
rep('url("bg-entrance.webp")', f'url("{data_uri("bg-entrance.webp")}")')
rep('src="logo-anim.webp"', f'src="{data_uri("logo-anim.webp")}"')
rep('const FALLBACK_CSV = "rules.csv";', 'const FALLBACK_CSV = "rules.csv";\n  const EMBEDDED_CSV = ' + json.dumps(csv, ensure_ascii=False).replace('</', '<\\/') + ';')
rep('const sources = SHEET_CSV_URL ? [SHEET_CSV_URL, FALLBACK_CSV] : [FALLBACK_CSV];', 'const sources = SHEET_CSV_URL ? [SHEET_CSV_URL] : [];')
rep('''      } catch (e) {}
    }
    return [];''', '''      } catch (e) {}
    }
    return parseCsv(EMBEDDED_CSV);''')
open(out, 'w', encoding='utf-8').write(s)
