"""Prepare bilingual survey aggregates locally; never export personal records."""
import argparse
import json
from collections import Counter
from pathlib import Path
from openpyxl import load_workbook

# Ordered options (lowest to highest where ordinal); aliases in Kazakh and Russian.
MAP = {
    'year': [('1-курс','1 курс'),('2-курс','2 курс'),('3-курс','3 курс'),('4-курс','4 курс')],
    'experience': [('6 айдан аз','Менее 6 месяцев'),('6 айдан 1 жылға дейін','От 6 месяцев до 1 года'),('1-2 жыл','1-2 года'),('2 жылдан астам','Более 2 лет')],
    'skill': [('Бастапқы деңгей','Начальный уровень'),('Орта деңгей','Средний уровень'),('Жоғары деңгей','Продвинутый уровень')],
    'frequency': [('Ешқашан','Никогда'),('Сирек','Редко'),('Кейде','Иногда'),('Жиі','Часто'),('Күн сайын','Каждый день')],
    'method': [('Өз бетімше, ЖИ қолданбай','Самостоятельно, без использования ИИ'),('ЖИ берген кеңестер мен түсіндірмелерді пайдалану арқылы','Использую подсказки и объяснения ИИ'),('ЖИ ұсынған дайын кодты пайдалану арқылы','Использую готовый код, предложенный ИИ'),('Әртүрлі тәсілдерді біріктіру арқылы','Комбинирую разные способы')],
    'speed': [('Баяулатады','Замедляет'),('Әсер етпейді','Не влияет'),('Аздап жылдамдатады','Немного ускоряет'),('Айтарлықтай жылдамдатады','Значительно ускоряет')],
    'understanding': [('Ешқашан','Никогда'),('Сирек','Редко'),('Кейде','Иногда'),('Жиі','Часто'),('Әрқашан','Всегда')],
    'independent': [('Өз бетімше орындай алмаймын','Не могу выполнить самостоятельно'),('Көп қателер жіберемін','Допускаю много ошибок'),('Жартылай орындай аламын','Могу выполнить частично'),('Аздаған қателермен орындай аламын','Могу выполнить с небольшими ошибками'),('Толық әрі дұрыс орындай аламын','Могу выполнить полностью и правильно')],
    'understanding_effect': [('Нашарлатады','Ухудшает'),('Әсер етпейді','Не влияет'),('Жақсартады','Улучшает'),('Жауап беруге қиналамын','Затрудняюсь ответить')],
    'difficulty': [('Ешқашан','Никогда'),('Сирек','Редко'),('Кейде','Иногда'),('Жиі','Часто'),('Әрқашан','Всегда')],
    'preferred': [('Кодты өз бетімше жазу','Самостоятельное написание кода'),('ЖИ берген кеңестер мен түсіндірмелерді пайдалану','Использование подсказок и объяснений ИИ'),('ЖИ ұсынған дайын кодты пайдалану','Использование готового кода, предложенного ИИ'),('Әртүрлі тәсілдерді біріктіру','Комбинирование разных способов')]
}
LABELS = {
    'year':['1','2','3','4'], 'experience':['<6 months','6–12 months','1–2 years','>2 years'], 'skill':['Beginner','Intermediate','Advanced'],
    'frequency':['Never','Rarely','Sometimes','Often','Daily'], 'method':['No AI','AI Hints','AI Solutions','Mixed'],
    'speed':['Slower','No change','Slightly faster','Much faster'], 'understanding':['Never','Rarely','Sometimes','Often','Always'],
    'independent':['Cannot complete','Many errors','Partially','Minor errors','Fully correct'], 'confidence':['1','2','3','4','5'],
    'understanding_effect':['Worsens','No change','Improves','Unsure'], 'difficulty':['Never','Rarely','Sometimes','Often','Always'],
    'preferred':['No AI','AI Hints','AI Solutions','Mixed']
}
# Offsets relative to the consent column in each language branch.
OFFSET={'year':1,'experience':2,'skill':3,'frequency':4,'method':6,'speed':7,'understanding':8,'independent':9,'confidence':10,'understanding_effect':11,'difficulty':12,'preferred':13}
NA={'ЖИ қолданбаймын','Не использую ИИ','Қолданбаймын','Не использую'}

def encode(key,value):
    if value is None or str(value).strip()=='' or str(value).strip() in NA:
        return None
    if key=='confidence':
        val=float(value)
        if val not in range(1,6): raise ValueError('Invalid confidence')
        return int(val)
    for i, options in enumerate(MAP[key],1):
        if str(value).strip() in options: return i
    raise ValueError(f'Unmapped answer in {key}: {value!r}')

def prepare(path):
    wb=load_workbook(path,read_only=True,data_only=True)
    sheet=wb.worksheets[0]
    it=sheet.iter_rows(values_only=True)
    header=next(it)
    if len(header)<33 or 'Сауалнама' not in str(header[2]):
        raise ValueError('Unexpected Google Forms export schema')
    records=[]; languages=Counter(); total=0; rejected=0; seen=set(); tools=Counter()
    for row in it:
        if not any(v is not None for v in row): continue
        total+=1
        lang=row[2]
        if lang not in ('Қазақша','Русский'): raise ValueError('Unknown survey language')
        base=3 if lang=='Қазақша' else 18
        if row[base] in ('Жоқ','Нет'):
            rejected+=1; continue
        if row[base] not in ('Иә','Да'): raise ValueError('Missing consent status')
        email=str(row[1] or '').strip().lower()
        if not email or email in seen: raise ValueError('Missing or duplicate email: inspect privately')
        seen.add(email)
        languages['Kazakh' if base==3 else 'Russian']+=1
        rec={k:encode(k,row[base+off]) for k,off in OFFSET.items()}
        records.append(rec)
        raw_tools=str(row[base+5] or '')
        for tool in set(t.strip() for t in raw_tools.split(',')):
            if tool in ('ChatGPT','Claude','Gemini','DeepSeek','GitHub Copilot'): tools[tool]+=1
            elif tool in ('Басқа','Другое'): tools['Other']+=1
    wb.close()
    users=[r for r in records if r['frequency'] is not None and r['frequency']>1]
    def counts(rs,k):
        c=Counter(str(r[k]) if r[k] is not None else 'missing' for r in rs)
        return dict(sorted(c.items()))
    def pairs(rs,a,b):
        c=Counter((r[a],r[b]) for r in rs if r[a] is not None and r[b] is not None)
        return [[x,y,n] for (x,y),n in sorted(c.items())]
    return {'data_type':'real survey aggregates','received':total,'excluded_no_consent':rejected,'consenting':len(records),'language_counts':dict(languages),'ai_users':len(users),'labels':LABELS,'all_counts':{k:counts(records,k) for k in LABELS},'ai_user_counts':{k:counts(users,k) for k in ['speed','understanding','independent','understanding_effect']},'tools_counts':dict(sorted(tools.items())), 'pairs':{k:pairs(users,'frequency',k) for k in ('speed','understanding','independent')}, 'method_independent':pairs(users,'method','independent')}

def main():
    p=argparse.ArgumentParser(); p.add_argument('xlsx',type=Path); p.add_argument('--output',type=Path,default=Path('data/survey_aggregates.json')); a=p.parse_args()
    result=prepare(a.xlsx); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Received {result['received']}; excluded {result['excluded_no_consent']}; consenting {result['consenting']}; AI users {result['ai_users']}. Only aggregates exported.")
if __name__=='__main__': main()
