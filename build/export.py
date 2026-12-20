"""Master exporter -> build/hub_data.json (Grade 10 content). Modules (each exposes build(D)):
export_themes.py (vocab/grammar/bee/theme tests/irregular), export_exams.py (past papers + model exams), export_writing.py (writing lab data).
Grade 10 source data: /home/claude/es10/data (units/, past/, models/, booster.json, partd.json).  Reference Grade 11 exporter: export11_reference.py"""
import json, os, sys, importlib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
TN = {1: 'New Media', 2: 'Climate Change', 3: 'Renewable Energy', 4: 'Civilisation'}
D = {'vocab': [], 'grammar': [], 'found': [], 'listen': [], 'pages': {}, 'themeKeys': [], 'tn': TN, 'exams': []}
for m in ('export_themes', 'export_exams', 'export_gt', 'export_writing'):
    if os.path.exists(os.path.join(H, m + '.py')):
        importlib.import_module(m).build(D); print('ok', m)
D['unitExams'] = {1: ['MT-01', 'MT-05', 'MT-09'], 2: ['MT-03', 'MT-06', 'MT-10'], 3: ['MT-02', 'MT-07'], 4: ['MT-04', 'MT-08']}
# ---- public trial exams (/trial): five full papers assembled from the bank (L from one paper, G/V from another, R from another, W from another) ----
import copy as _copy
_by = {x['id']: x for x in D['exams']}
for _n, _l, _g, _r, _w in [(1, 'MT-01', 'MK-G01', 'MT-02', 'MT-03'), (2, 'MT-04', 'MK-G02', 'MT-05', 'MT-06'), (3, 'MT-07', 'MK-G03', 'MT-08', 'MT-09'),
                           (4, 'MT-10', 'MK-G04', 'MT-11', 'MT-12'), (5, 'MT-13', 'MK-G05', 'MT-14', 'MT-15')]:
    _L, _G, _R, _W = _by[_l], _by[_g], _by[_r], _by[_w]
    D['exams'].append(dict(id=f'TX-0{_n}', label=f'Trial Exam {_n}', kind='trial',
        l1=_copy.deepcopy(_L['l1']), l2=_copy.deepcopy(_L['l2']), grm=_copy.deepcopy(_G['grm']), vcb=_copy.deepcopy(_G['vcb']),
        r1=_copy.deepcopy(_R['r1']), r2=_copy.deepcopy(_R['r2']),
        w1=_W['w1'], w2=_W['w2'], w1type=_W.get('w1type'), w2type=_W.get('w2type')))
json.dump(D, open(os.path.join(H, 'hub_data.json'), 'w'), ensure_ascii=False)
print('hub_data.json', os.path.getsize(os.path.join(H, 'hub_data.json')) // 1024, 'KB')
