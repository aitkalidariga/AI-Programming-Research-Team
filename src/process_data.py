"""Reproduce Task 3 using aggregate survey frequencies, not synthetic scores."""
import csv
import json
from pathlib import Path
from statistics import median
from scipy.stats import spearmanr, mannwhitneyu
import yaml

ROOT=Path(__file__).resolve().parents[1]

def holm(p):
    m=len(p); out=[0.0]*m; prev=0.0
    for j,i in enumerate(sorted(range(m),key=lambda i:p[i])):
        prev=max(prev,min(1.0,(m-j)*p[i])); out[i]=prev
    return out

def expand(triples):
    x=[]; y=[]
    for a,b,n in triples:
        x.extend([a]*n); y.extend([b]*n)
    return x,y

def write_csv(path,header,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)

def validate(d):
    assert d['data_type']=='real survey aggregates'
    assert d['received']==d['consenting']+d['excluded_no_consent']
    assert sum(d['language_counts'].values())==d['consenting']
    assert all(sum(v.values())==d['consenting'] for v in d['all_counts'].values())
    assert all(sum(v.values())==d['ai_users'] for v in d['ai_user_counts'].values())
    assert d['ai_users']==sum(v for k,v in d['all_counts']['frequency'].items() if k not in ('1','missing'))
    for key, triples in d['pairs'].items():
        assert sum(n for _,_,n in triples)<=d['ai_users']
        assert all(2<=a<=5 and 1<=b<=len(d['labels'][key]) and n>0 for a,b,n in triples)
    assert sum(n for _,_,n in d['method_independent'])<=d['ai_users']

def analyze():
    config=yaml.safe_load((ROOT/'configs/config.yaml').read_text(encoding='utf-8')); d=json.loads((ROOT/config['input_file']).read_text(encoding='utf-8'))
    validate(d); out=ROOT/config['output_dir']; figs=ROOT/config['figure_dir']; out.mkdir(exist_ok=True); figs.mkdir(parents=True, exist_ok=True)
    rows=[]
    for population, data in [('All consenting',d['all_counts']),('AI users',d['ai_user_counts'])]:
        for key,c in data.items():
            total=sum(c.values()); valid=total-c.get('missing',0)
            for i,label in enumerate(d['labels'][key],1):
                n=c.get(str(i),0); rows.append([population,key,label,n,total,valid,round(100*n/valid,4) if valid else ''])
            rows.append([population,key,'Missing / not applicable',c.get('missing',0),total,valid,''])
    write_csv(out/'descriptive_statistics.csv',['population','variable','response','count','population_n','valid_n','percent_of_valid'],rows)
    tests=[]
    for rq,key in [('RQ1','speed'),('RQ2a','understanding'),('RQ2b','independent')]:
        x,y=expand(d['pairs'][key]); res=spearmanr(x,y)
        tests.append([rq,f'Frequency vs {key}','Spearman rho',len(x),'',float(res.statistic),float(res.pvalue)])
    g={i:[] for i in range(1,5)}
    for a,b,n in d['method_independent']: g[a].extend([b]*n)
    a,b=g[2],g[3]; u=mannwhitneyu(a,b,alternative='two-sided',method='asymptotic')
    r=2*u.statistic/(len(a)*len(b))-1
    tests.append(['RQ3','Hints vs solutions: independent accuracy','Mann–Whitney U / rank-biserial',len(a),len(b),float(r),float(u.pvalue)])
    adj=holm([t[-1] for t in tests]); alpha=config['alpha']
    write_csv(out/'hypothesis_tests.csv',['question','comparison','method','n_or_n_hints','n_solutions','effect','p_raw','p_holm','significant_at_0.05'],[t+[p,p<alpha] for t,p in zip(tests,adj)])
    write_csv(out/'group_comparison.csv',['method','all_respondents','ai_users_with_valid_independent','median_independent_1_to_5','fully_correct_n','fully_correct_percent'],[[d['labels']['method'][i-1],d['all_counts']['method'].get(str(i),0),len(g[i]),median(g[i]) if g[i] else '',g[i].count(5),round(100*g[i].count(5)/len(g[i]),4) if g[i] else ''] for i in g])
    write_csv(out/'tools.csv',['tool','respondents_selecting'],sorted(d['tools_counts'].items(),key=lambda x:-x[1]))
    lines=[f"Received: {d['received']}; excluded without consent: {d['excluded_no_consent']}; consenting: {d['consenting']}; AI users: {d['ai_users']}", 'Exploratory, two-sided tests; Holm across four tests; ordinal self-reports, not objective performance.']
    for t,p in zip(tests,adj): lines.append(f'{t[0]} | {t[1]} | n={t[3]}'+(f' vs {t[4]}' if t[4] else '')+f' | effect={t[5]:.4f} | p={t[6]:.6f} | Holm p={p:.6f}')
    lines.append(f'RQ3 U={u.statistic:.1f}; positive rank-biserial favors hints. No causal interpretation.')
    (out/'analysis_log.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8'); print('\n'.join(lines))
    return d, g, figs

if __name__ == "__main__":
    analyze()
