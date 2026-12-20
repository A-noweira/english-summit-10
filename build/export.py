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
# ---- the compiled final paper (/final): grade 10, 60 marks, 150 minutes (source: the compiled paper + its key) ----
_by = {x['id']: x for x in D['exams']}
_L10, _G10, _R10a, _R10b = _by['EX-L01'], _by['GV-05'], _by['EX-R07'], _by['EX-R01']
D['exams'] = [x for x in D['exams'] if x.get('id') != 'FN-10']
D['exams'].append(dict(id='FN-10', label='Final Exam \u00b7 \u0627\u0644\u0627\u0645\u062a\u062d\u0627\u0646 \u0627\u0644\u0646\u0647\u0627\u0626\u064a', kind='final', vfirst=True,
    l1=dict(intro=_L10['l1']['intro'], items=_copy.deepcopy(_L10['l1']['items']), audio='audio/final10_l1.mp3'),
    l2=dict(intro=_L10['l2']['intro'], p1=_copy.deepcopy(_L10['l2']['p1']), p2=_copy.deepcopy(_L10['l2']['p2']), audio='audio/final10_l2.mp3'),
    grm=_copy.deepcopy(_G10['grm']), vcb=_copy.deepcopy(_G10['vcb']),
    r1=_copy.deepcopy(_R10a['r1']), r2=_copy.deepcopy(_R10b['r2']),
    w1=dict(title='Use of Smart Phones Apps by Adults and Teenagers', ylabel='Percentage of Using Smart Phones Apps', unit='%',
            categories=['Shopping', 'Social Media', 'Playing Games', 'Learning'],
            series=[{'name': 'Adults', 'values': [30, 35, 20, 50]}, {'name': 'Teenagers', 'values': [45, 85, 70, 30]}]),
    w1type='CH',
    w2=dict(formal=True,
            situation='Imagine you are Salim/Salma. You noticed that most of students in your school use plastic bags instead of reuseable shopping bags.',
            task='Write a formal email to your teacher asking him or her to give advice for students about using reuseable shopping bags.',
            bullets=['Why reuseable shopping bags are important.', 'How plastic bags harm the environment.', 'How students can encourage others to use reusable shopping bags.']),
    w2type='IE'))
print('FN-10 added', [x['id'] for x in D['exams'] if x['id'] == 'FN-10'])
json.dump(D, open(os.path.join(H, 'hub_data.json'), 'w'), ensure_ascii=False)
print('hub_data.json', os.path.getsize(os.path.join(H, 'hub_data.json')) // 1024, 'KB')
