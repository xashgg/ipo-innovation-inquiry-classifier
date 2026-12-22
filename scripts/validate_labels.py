"""Validate CSV preservation and label logic. No classification model."""
D = ['D1_TECHNICAL_SUBSTANCE', 'D2_INVESTMENT_DEVELOPMENT', 'D3_PROTECTION_APPROPRIABILITY', 'D4_DISCLOSURE_CREDIBILITY', 'D5_IMPLEMENTATION_COMMERCIALIZATION']
AUX = ['ATTR_NOVELTY', 'ATTR_NONRIVALRY', 'ATTR_PARTIAL_EXCLUDABILITY', 'A1_DISCLOSURE', 'A2_FINANCIAL_REPORTING', 'A3_MANAGEMENT_CONTROL', 'A4_TAXATION', 'A5_FINANCING_CONTRACTING', 'E1_RD_RECORDS', 'E2_PATENT_DOCUMENTS', 'E3_TRADE_SECRETS_PROPRIETARY_TECH', 'E4_NARRATIVE_DISCLOSURE', 'E5_SCIENTIFIC_CLINICAL_EVIDENCE', 'E6_IMPLEMENTATION_EVIDENCE', 'E7_FINANCIAL_ACCOUNTING_RECORDS', 'E8_CONTRACTS_LEGAL_DOCUMENTS', 'S1_INFORMATION_REQUEST', 'S2_EVIDENCE_SUBSTANTIATION', 'S3_SUBSTANTIVE_CHALLENGE', 'S4_REMEDIATION']

def derive(values):
    if len(values) != 5 or any(type(v) is not int or v not in (0,1,9) for v in values):
        raise ValueError("Expected five integer labels in {0,1,9}")
    return 1 if 1 in values else 9 if 9 in values else 0

AUDIT = ['LABEL_EVIDENCE','CODING_NOTE','REVIEW_REQUIRED','REVIEW_REASON','CODING_VERSION']
APPENDED = D + AUX + ['INNOVATION'] + AUDIT
VERSION = '1.3.0'

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate(row, question, order, lookup):
    import json
    labels = D + AUX + ['INNOVATION']
    require(all(row[k] in ('0','1','9') for k in labels), 'Invalid label')
    v = {k:int(row[k]) for k in labels}
    expected = derive([v[k] for k in D])
    require(v['INNOVATION']==expected, 'Incorrect INNOVATION')
    if expected != 1:
        require(all(v[k]==expected for k in AUX), 'Incorrect auxiliary gate')
    require(row['REVIEW_REQUIRED'] in ('0','1'), 'Invalid review flag')
    if 9 in v.values():
        require(row['REVIEW_REQUIRED']=='1', 'Unresolved label must be reviewed')
    if not question.strip():
        require(all(x==9 for x in v.values()), 'Blank question must be unresolved')
    if row['REVIEW_REQUIRED']=='1':
        require(bool(row['REVIEW_REASON'].strip()), 'Review reason required')
    else:
        require(row['REVIEW_REASON']== '', 'Review reason must be empty when flag is 0')
    require(row['CODING_VERSION']==VERSION, 'Incorrect version')
    evidence=json.loads(row['LABEL_EVIDENCE'])
    require(isinstance(evidence,dict), 'Evidence must be JSON object')
    require(set(evidence)=={k for k in D+AUX if v[k]==1}, 'Evidence keys must match positive predicted labels')
    for spans in evidence.values():
        require(isinstance(spans,list) and bool(spans), 'Missing evidence spans')
        for span in spans:
            require(isinstance(span,dict) and set(span)=={'order','quote'}, 'Invalid evidence object')
            o,q=span['order'],span['quote']
            require(isinstance(o,str) and isinstance(q,str) and bool(q.strip()), 'Invalid evidence values')
            if o==order:
                source=question
            else:
                require(o in lookup and len(lookup[o])==1, 'Missing or ambiguous same-letter reference')
                require(bool(row['CODING_NOTE'].strip()), 'Cross-reference explanation required')
                source=lookup[o][0]
            require(q in source, 'Evidence must quote identified question verbatim')

def read_csv(path):
    import csv
    with open(path,encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f,strict=True))
    require(bool(rows), 'Missing header')
    header,*data=rows
    require(len(header)==len(set(header)), 'Duplicate header')
    require(all(len(r)==len(header) for r in data), 'Malformed record width')
    return header,data

def validate_csv(source, output):
    h,rows=read_csv(source); oh,out=read_csv(output)
    candidates=[x for x in ('comment','问题') if x in h]
    require(len(candidates)==1, 'Expected exactly one question column')
    column=candidates[0]
    orders=[x for x in ('Order','序号') if x in h]
    require('ID' in h and len(orders)==1, 'Expected ID and exactly one order column')
    ii,oi,qi=map(h.index,('ID',orders[0],column))
    groups={}
    for r in rows:
        if r[ii].strip() and r[oi].strip():
            groups.setdefault(r[ii],{}).setdefault(r[oi],[]).append(r[qi])
    require(not set(h)&set(APPENDED), 'Input column collision')
    require(oh==h+APPENDED, 'Incorrect output schema')
    require(len(rows)==len(out), 'Record count changed')
    for i,(a,b) in enumerate(zip(rows,out),2):
        try:
            require(a==b[:len(h)], 'Source record changed')
            validate(dict(zip(oh,b)),a[qi],a[oi],groups.get(a[ii],{}))
        except (ValueError,KeyError,TypeError) as e:
            raise ValueError(f'CSV record {i}: {e}') from e
    return len(rows)

if __name__=='__main__':
    import argparse
    from itertools import product
    parser=argparse.ArgumentParser(description='Validate classified CSV; no classification model or network access.')
    parser.add_argument('source',nargs='?'); parser.add_argument('output',nargs='?')
    args=parser.parse_args()
    if args.source or args.output:
        require(bool(args.source and args.output),'Provide both CSV paths')
        print(f'{validate_csv(args.source,args.output)} records passed')
    else:
        for v in product((0,1,9),repeat=5):
            require(derive(list(v))==(1 if 1 in v else 0 if all(x==0 for x in v) else 9),'Logic test failed')
        print('243 core-label combinations passed')
