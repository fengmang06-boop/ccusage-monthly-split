"""Print a billing-period per-project split from a local ccusage export. No network."""
import argparse, json, re
from datetime import date
from decimal import Decimal
from pathlib import Path

def unique_fields(pairs):
    fields={}
    for name,value in pairs:
        if name in fields:
            raise ValueError("Duplicate JSON field")
        fields[name]=value
    return fields

def allocate(data,month,paid):
    calendar=bool(re.fullmatch(r'(?!0000)[0-9]{4}-(0[1-9]|1[0-2])',month))
    if not calendar:
        if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2} to [0-9]{4}-[0-9]{2}-[0-9]{2}',month):
            raise ValueError("Use YYYY-MM or YYYY-MM-DD to YYYY-MM-DD")
        start,end=(date.fromisoformat(d).isoformat() for d in month.split(' to '))
        if start>end:
            raise ValueError("Start date must be on or before the end date")
    if not re.fullmatch(r'\d{1,9}(\.\d{1,2})?',paid):
        raise ValueError("Use a nonnegative amount with up to two decimals")
    cents=int(Decimal(paid)*100)
    totals={}
    report_count=0
    for project,days in data['projects'].items():
        if not project or project!=project.strip() or not isinstance(days,list):
            raise ValueError("Invalid project key or rows")
        seen=set()
        for row in days:
            if row.get('project',project)!=project:
                raise ValueError("Conflicting project on daily row")
            key=date.fromisoformat(row['date']).isoformat()
            if key!=row['date']:
                raise ValueError("Use YYYY-MM-DD dates")
            if key in seen:
                raise ValueError("Duplicate project day")
            seen.add(key)
            count=row['totalTokens']
            if type(count) is not int or count<0:
                raise ValueError("Invalid token count")
            report_count+=count
            if not (key[:7]==month if calendar else start<=key<=end):
                continue
            if count:
                totals[project]=totals.get(project,0)+count
    if 'totals' in data:
        expected=data['totals']['totalTokens']
        if type(expected) is not int or expected!=report_count:
            raise ValueError("Report total does not match all project days")
    total=sum(totals.values())
    if not total:
        raise ValueError("No positive usage for that period")
    shares={p:divmod(cents*t,total) for p,t in totals.items()}
    extra=cents-sum(x[0] for x in shares.values())
    bonus=set(sorted(shares,key=lambda p:(-shares[p][1],p.encode('utf-16-be')))[:extra])
    return [(p,totals[p],shares[p][0]+int(p in bonus)) for p in sorted(totals)]

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path)
    parser.add_argument('month',help='YYYY-MM or a quoted inclusive range, e.g. "2026-11-30 to 2026-12-14"')
    parser.add_argument('paid')
    args=parser.parse_args()
    try:
        rows=allocate(json.loads(args.file.read_text(encoding='utf-8-sig'),object_pairs_hook=unique_fields),args.month,args.paid)
        for project,count,cents in rows:
            print(f'{cents//100}.{cents%100:02d}\t{count}\t{json.dumps(project)}')
    except (OSError,KeyError,TypeError,ValueError,AttributeError) as exc:
        parser.error(str(exc))
