import statistics
def summarise(values):
    return {"n":len(values),"mean":round(statistics.mean(values),2),
            "median":statistics.median(values),"stdev":round(statistics.pstdev(values),2) if len(values)>1 else 0}
def group_summary(rows,key,value):
    groups={}
    for r in rows: groups.setdefault(r[key],[]).append(r[value])
    return {k:summarise(v) for k,v in sorted(groups.items())}
def report_text(summary):
    return "\n".join(f"{k}: n={v['n']} mean={v['mean']} median={v['median']}" for k,v in summary.items())
if __name__=="__main__":
    rows=[{"dept":"R&D","tenure":4},{"dept":"R&D","tenure":6},{"dept":"Ops","tenure":3}]
    print(report_text(group_summary(rows,"dept","tenure")))
