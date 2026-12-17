"""Generate the two dashboards and select a lesson. Python 3.9+, no dependencies."""
import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROGRESS = ROOT / "Learning-Progress.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(rows):
    result = {r["id"]: r for r in rows}
    require(len(result) == len(rows), "Duplicate ID")
    return result


def initial(t):
    return dict(id=t["id"], title=t["title"], article_sent=False, email_sent_date=None,
                email_message_id=None, article_title=None, reading_completed=False,
                reading_completion_date=None, retest_completed=False, retest_score=None,
                mastered=False, next_review=None, notes="", delivery_history=[])


def validate(topics, progress):
    require(topics.keys() == progress.keys(), "Unmatched progress IDs")
    require(len({t["title"].casefold() for t in topics.values()}) == len(topics), "Duplicate topic")
    fields = """id title category subcategory subtopics description knowledge confidence priority
    severity evidence question_ids sources identified last_assessed minutes status hands_on eligible
    practical_ability correct incorrect next_retest prerequisites history repeat_requested""".split()
    for key, t in topics.items():
        p = progress[key]
        require(set(fields) <= t.keys() and initial(t).keys() <= p.keys(), key + " missing fields")
        require(t["priority"] in [f"P{i}" for i in range(6)], key)
        require(t["status"] in ("active","improved","inactive","mastered"), key)
        require(p["title"] == t["title"], key)
        require(all(type(t[x]) is bool for x in ("hands_on","eligible","repeat_requested")), key)
        require(all(type(p[x]) is bool for x in ("article_sent","reading_completed","retest_completed","mastered")), key)
        k = t["knowledge"]
        require(k is None or (len(k) == 2 and 0 <= k[0] <= k[1] <= 100), key)
        require(all(x in topics and x != key for x in t["prerequisites"]), key)
        require(all((ROOT.parent / x).is_file() for x in t["sources"]), key + " source")
        require(isinstance(p["delivery_history"], list) and isinstance(t["history"], list), key)
        if p["article_sent"]:
            require(p["delivery_history"] and p["email_sent_date"] and p["article_title"], key)
        for d in [t["identified"], t["last_assessed"], t["next_retest"], p["email_sent_date"],
                  p["reading_completion_date"], p["next_review"]]:
            if d:
                date.fromisoformat(d)


def queue(topics, progress):
    pool = {i for i,t in topics.items() if t["eligible"] and t["status"] in ("active","improved")
            and not progress[i]["mastered"] and (not progress[i]["article_sent"] or t["repeat_requested"])}
    def rank(i):
        t = topics[i]
        band = t["knowledge"]
        return (t["priority"], "deepeval" in t["title"].lower(),
                sum(band)/2 if band else 101, -t["incorrect"], i)
    ranked = sorted(pool, key=rank)
    result = []
    while ranked:
        ready = [i for i in ranked if not any(j in ranked and topics[j]["priority"] <= topics[i]["priority"]
                                              for j in topics[i]["prerequisites"])]
        require(ready, "Circular prerequisites")
        result.append(ready[0])
        ranked.remove(ready[0])
    return result


def table(header, rows):
    def line(row):
        return "|" + "|".join(str(v if v is not None else "—").replace("|", "\\|").replace("\n"," ") for v in row) + "|"
    return "\n".join([line(header), line(["---"]*len(header))] + [line(r) for r in rows]) + "\n"


def render(topics, progress):
    order = queue(topics, progress)
    rest = [i for i in topics if i not in order]
    gaps, learning = [], []
    for i in order + rest:
        t,p = topics[i],progress[i]
        k = t["knowledge"]
        links = " ".join(f"[{n}]({Path(x).relative_to('Gaps') if x.startswith('Gaps/') else '../'+x})"
                         for n,x in enumerate(t["sources"],1))
        gaps.append([i,t["title"],t["priority"],f'{k[0]}–{k[1]}%' if k else "Unassessed",
                     t["confidence"],t["correct"],t["incorrect"],t["status"],t["minutes"],
                     t["practical_ability"],t["evidence"],", ".join(t["question_ids"]),links])
        check = lambda field: "☑" if p[field] else "☐"
        learning.append([i,p["title"],check("article_sent"),p["email_sent_date"],p["email_message_id"],
                         check("reading_completed"),check("retest_completed"),p["retest_score"],
                         check("mastered"),p["next_review"],p["notes"]])
    next_up = order[0]+" · "+topics[order[0]]["title"] if order else "Queue complete"
    summary = f"# Backend learning queue\n\n**Next eligible lesson** · {next_up}\n\n{len(order)} eligible topics. "
    summary += "Rows in queue order, followed by excluded or completed topics. Bands describe narrow checks only. "
    summary += "[Full evidence and dates](Gap-Tracker.json) · [Progress](Learning-Progress.md) · [Exam history](Exam-History.md)\n\n"
    head = "ID|Topic|Tier|Knowledge|Confidence|Right|Wrong|Status|Minutes|Practical|Evidence|Questions|Notes".split("|")
    body = summary + table(head, gaps[:len(order)])
    if rest:
        body += "\n## Outside the current article queue\n\n" + table(head, gaps[len(order):])
    progress_head = "ID|Topic|Sent|Date|Reference|Read|Retested|Score|Mastered|Review|Notes".split("|")
    return {"Knowledge-Gaps.md":body, "Learning-Progress.md":"# Learning progress\n\nDelivery, reading, retesting and mastery are independent. [Queue](Knowledge-Gaps.md)\n\n"+table(progress_head,learning)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action",choices=["build","check","next","sent"])
    parser.add_argument("details",nargs="*")
    args = parser.parse_args()
    topics = unique(json.loads((ROOT/"Gap-Tracker.json").read_text())["topics"])
    data = json.loads(PROGRESS.read_text()) if PROGRESS.exists() else {"topics":[]}
    progress = unique(data["topics"])
    if args.action == "build":
        for i,t in topics.items():
            progress.setdefault(i,initial(t))["title"] = t["title"]
    validate(topics,progress)
    if args.action == "sent":
        key, day, message, title = args.details
        p = progress[key]
        require(message.strip() and title.strip(), "Confirmed reference and title required")
        require(not any(e["reference"] == message for v in progress.values() for e in v["delivery_history"]), "Already recorded")
        require(not p["article_sent"] or topics[key]["repeat_requested"], "Already sent")
        p.update(article_sent=True,email_sent_date=day,email_message_id=message,article_title=title)
        p["delivery_history"].append(dict(date=day,reference=message,title=title))
        topics[key]["repeat_requested"] = False
        validate(topics,progress)
    pages = render(topics, progress)
    if args.action in ("sent","build"):
        data["topics"] = list(progress.values())
        PROGRESS.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
        if args.action == "sent":
            tracker = ROOT/"Gap-Tracker.json"
            original = json.loads(tracker.read_text())
            if original["topics"] != list(topics.values()):
                original["topics"] = list(topics.values())
                tracker.write_text(json.dumps(original,ensure_ascii=False,indent=2)+"\n")
        for name,body in pages.items():
            (ROOT/name).write_text(body)
    if args.action == "check":
        for name,body in pages.items():
            require((ROOT/name).read_text()==body, "Stale dashboard "+name)
    order = queue(topics,progress)
    print(order[0],topics[order[0]]["title"]) if order else print("Queue complete")


if __name__ == "__main__":
    main()
