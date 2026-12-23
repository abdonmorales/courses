#!/usr/bin/env python3
"""Generate every page of the site from tools/courses.py and the files/ tree."""
import html
import json
import os
import re
from pathlib import Path
from urllib.parse import quote

from courses import EARLIER, FALL26, FILE_OWNERS, MATERIAL_NOTE, OTHER, SUMMER26

ROOT = Path(__file__).resolve().parent.parent
SCHEDULES = json.loads((ROOT / "tools" / "schedules.json").read_text())
ALL = FALL26 + SUMMER26 + EARLIER + OTHER
BY_PAGE = {c["page"]: c for c in ALL}
FONTS = ("https://fonts.googleapis.com/css?family=Open+Sans:400,700|Source+Sans+Pro:300,400,600,700"
         "|Source+Serif+Pro:400,600,700")
CM_FONT = "https://cdn.jsdelivr.net/gh/dreampulse/computer-modern-web-font@master/fonts.css"
ECE316_TOPICS = [
    "Intro to Digital Design", "Boolean Algebra", "Boolean Algebra II", "Combinational Logic",
    "Verilog for Combinational Logic", "Verilog for Combinational Logic II", "Karnaugh Maps",
    "Basic Storage Elements", "Finite State Machines", "Finite State Machines II", "Registers",
    "Verilog for Sequential Logic", "FPGA Design Implementation", "Datapath Components I",
    "Datapath Components II", "Datapath Components III", "Datapath Components IV", "RTL Design",
    "Timing", "Advanced Logic Optimization", "Advanced FSM Optimization", "Memory Components",
]


def e(text):
    return html.escape(text, quote=True)


def link(path, label):
    return f'<a href="{quote(path)}">{e(label)}</a>'


def ul(items, cls=""):
    attr = f' class="{cls}"' if cls else ""
    return f"<ul{attr}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, rows, widths=None):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f'<td data-label="{e(head[i])}">{e(c)}</td>' for i, c in enumerate(r)) + "</tr>"
                   for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


# ---------------------------------------------------------------- navigation

def nav_item(label, target):
    if isinstance(target, str):
        return f'<li><a href="{target}">{e(label)}</a></li>'
    items = "".join(f'<li><a href="{href}">{e(text)}</a></li>' for text, href in target)
    return (f'<li class="drop"><button type="button" aria-expanded="false">{e(label)}</button>'
            f'<ul class="menu">{items}</ul></li>')


def navbar(brand, brand_href, items):
    return (f'<header class="bar"><div class="wrap"><a class="brand" href="{brand_href}">{e(brand)}</a>'
            '<button type="button" class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav">'
            '<span></span><span></span><span></span></button>'
            '<nav id="nav"><ul>' + "".join(nav_item(*i) for i in items) + '</ul>'
            '<div class="search"><input id="q" type="search" placeholder="Search courses" aria-label="Search courses" '
            'autocomplete="off"><div id="res" hidden></div></div></nav></div></header>')


def site_menus():
    def menu(courses):
        return [(c["code"], f'{c["page"]}.html') for c in courses]
    return [("Fall 2026", menu(FALL26)), ("Summer 2026", menu(SUMMER26)),
            ("Earlier", [("All earlier courses", "archive.html")]), ("Calendar", "calendar.html")]


def document(title, body_class, header, main):
    cm = f'<link rel="stylesheet" href="{CM_FONT}">\n' if body_class == "t103" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<link rel="stylesheet" href="{e(FONTS)}">
{cm}<link rel="stylesheet" href="style.css">
</head>
<body class="{body_class}">
{header}
<main class="wrap">
{main}
<footer>Abdon Morales · UT Austin · <a href="index.html">All courses</a> · <a href="archive.html">Earlier courses</a> · Layouts inspired by Stanford CS course sites.</footer>
</main>
<script src="site.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- course pages

def material_links(folder):
    links = []
    for f in sorted((ROOT / folder).iterdir(), key=lambda p: natural(p.name)):
        name = f.stem
        name = re.sub(r"^(HW_HW\d_|HW_|Psets_|Practice-Exam_|Midterm-I+-Review_)", "", name)
        m = re.match(r"HW_HW(\d)_", f.stem)
        if m:
            name = f"HW {m[1]}: {name}"
        elif f.stem.startswith("HW_"):
            name = "Homework " + name.replace("hw", "").replace("_prob", "").replace("_fa26", "")
        elif f.stem.startswith("Psets_"):
            name = "Problem set " + re.sub(r"\D", "", name.split("_")[-1])
        elif f.stem.startswith("Practice-Exam_"):
            name = "Practice " + {"Exam1": "exam 1", "Exam2": "exam 2", "ExamFinal": "final exam"}.get(name, name)
        name = name.replace("-", " ").replace("_", " ").strip()
        links.append(link(f"{folder}/{f.name}", name[:1].upper() + name[1:]))
    return links


def natural(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def lectures_316():
    rows = []
    for n, topic in enumerate(ECE316_TOPICS, 1):
        notes = next((ROOT / "files/ece316").glob(f"lect{n}-notes-*.pdf"))
        rows.append(f'<tr><td data-label="Lecture">{n}</td><td data-label="Topic">{e(topic)}</td>'
                    f'<td data-label="Slides">{link(f"files/ece316/lect{n}.pdf", "slides")}</td>'
                    f'<td data-label="Notes">{link(f"files/ece316/{notes.name}", "my notes")}</td></tr>')
    return ('<div class="table-wrap"><table><thead><tr><th>Lecture</th><th>Topic</th><th>Slides</th><th>Notes</th></tr>'
            '</thead><tbody>' + "".join(rows) + "</tbody></table></div>")


def schedule_of(d):
    rows = d.get("schedule") or SCHEDULES.get(d.get("schedule_key"))
    return table(d["schedule_head"], rows) if rows else ""


def sections_of(c):
    """Ordered (id, menu label, heading, html). Only sections with content exist."""
    out = []

    def add(sid, menu, heading, body):
        if body:
            out.append((sid, menu, heading, body))

    about = f'<p>{c["about"]}</p>' if c.get("about") else ""
    facts = []
    if c.get("prereq"):
        facts.append(f'<b>Prerequisite:</b> {e(c["prereq"])}')
    if c.get("credits"):
        facts.append(f'<b>Credit:</b> {e(c["credits"])}')
    about += "".join(f"<p>{f}</p>" for f in facts)
    add("overview", "Overview", "Course overview", about)

    if c.get("staff"):
        add("staff", "Staff", "Staff", '<div class="cards">' + "".join(
            f'<div class="card"><b>{e(n)}</b><div class="muted">{e(r)}</div>' + (f"<p>{e(x)}</p>" if x else "") + "</div>"
            for n, r, x in c["staff"]) + "</div>")

    if c.get("topics"):
        add("topics", "Topics", "Topics", ul([e(t) for t in c["topics"]]))

    for i, t in enumerate(c.get("terms", [])):
        parts = []
        if t.get("meta"):
            parts.append("<p>" + "<br>".join(f"<b>{e(k)}:</b> {e(v)}" for k, v in t["meta"]) + "</p>")
        if t.get("books"):
            parts.append("<h3>Textbooks and tools</h3>" + ul(t["books"]))
        if t.get("grading"):
            parts.append("<h3>Grading</h3>" + table(["Component", "Weight"], t["grading"]))
        if t.get("key"):
            parts.append("<h3>Key dates</h3>" + ul([f"<b>{e(d)}</b> · {e(w)}" for d, w in t["key"]]))
        if t.get("schedule"):
            parts.append("<h3>Schedule</h3>" + schedule_of(t))
        if not parts:
            parts.append("<p>I took the course this term.</p>")
        slug = re.sub(r"\W+", "", t["term"].lower())
        label = t["term"] + (" syllabus" if t.get("syllabus_only") else "")
        add(slug, label, label, "".join(parts))

    add("schedule", "Calendar", "Calendar", schedule_of(c) if c.get("schedule_head") else "")
    add("assignments", "Assignments", "Assignments", ul([e(a) for a in c["assignments"]]) if c.get("assignments") else "")

    exams = [e(x) for x in c.get("exams", [])]
    exams += [f"<b>{e(d)}</b> · {e(w)}" for d, w in c.get("key", []) if re.search("Midterm|Final|Exam", w)]
    add("exams", "Exams", "Exams", ul(exams) if exams else "")
    add("grading", "Grading", "Grading", table(["Component", "Weight"], c["grading"]) if c.get("grading") else "")

    if c.get("lectures316"):
        add("lectures", "Lectures", "Lecture slides and notes", lectures_316())
    if c.get("materials"):
        add("materials", "Materials", "Materials",
            f'<p class="muted">{MATERIAL_NOTE}</p>' + ul(material_links(c["materials"]), "cols"))

    res = []
    if c.get("files"):
        res.append(f'<a href="{c["files"]}.html">All course files</a>')
    res += c.get("books", []) + [e(r) for r in c.get("resources", [])]
    add("resources", "Resources", "Textbooks and resources", ul(res) if res else "")
    return out


def course_nav(c, secs):
    ids = [s[0] for s in secs]
    labels = {s[0]: s[1] for s in secs}

    def group(name, members):
        have = [(labels[m], f"#{m}") for m in members if m in ids]
        if len(have) > 1:
            return [(name, have)]
        return [(t, h) for t, h in have]

    term_ids = [i for i in ids if re.match(r"(fall|spring|summer)\d|coursematerials", i)]
    items = []
    items += group("Course", ["overview", "staff", "grading", "topics"])
    items += group("Terms", term_ids)
    items += group("Schedule", ["schedule", "assignments", "exams"])
    items += group("Materials", ["lectures", "materials", "resources"])
    return items


def quick_links(c, secs):
    links = [f'<a href="#{s[0]}">{e(s[1])}</a>' for s in secs]
    if c.get("files"):
        links.append(f'<a href="{c["files"]}.html">Course files</a>')
    return links


def course_page(c):
    secs = sections_of(c)
    layout = c["layout"]
    when = " · ".join(x for x in (c["term"], c.get("meets"), c.get("room")) if x)
    title = f'<div class="title"><h1>{e(c["code"])}: {e(c["title"])}</h1><p class="when">{e(when)}</p></div>'
    notice = ""
    if c in FALL26 + SUMMER26:
        notice = f'This course ran in {c["term"]} and has ended. Dates are as the syllabus listed them.'
    notice_html = f'<div class="notice">{e(notice)}</div>' if notice else ""
    key = ul([f"<b>{e(d)}</b> · {e(w)}" for d, w in c.get("key", [])], "plain") if c.get("key") else ""
    body = "".join(f'<section id="{i}"><h2>{e(h)}</h2>{b}</section>' for i, _, h, b in secs)

    if layout == "t103":
        side = f'<aside><h4>Quick links</h4>{ul(quick_links(c, secs), "plain")}</aside>'
        main = title + f'<div class="with-side"><div>{notice_html}{body}</div>{side}</div>'
    elif layout == "t109":
        left = "".join(f'<p><b>{e(n)}</b><br><span class="muted">{e(r)}</span></p>' for n, r, _ in c.get("staff", []))
        if not left and c.get("terms"):
            left = "".join(f'<p><b>{e(v)}</b><br><span class="muted">{e(k)}, {e(c["terms"][0]["term"])}</span></p>'
                           for k, v in c["terms"][0]["meta"] if k == "Instructor")
        side_left = f'<aside><h4>Teaching team</h4>{left}</aside>' if left else "<aside></aside>"
        right = f'<h4>Resources</h4>{ul(quick_links(c, secs), "plain")}'
        if key:
            right += f"<h4>Key dates</h4>{key}"
        main = title + f'<div class="three">{side_left}<div>{notice_html}{body}</div><aside>{right}</aside></div>'
    elif layout == "t212":
        boxes = []
        material = [x for x in quick_links(c, secs) if re.search("Materials|Resources|Course files|Schedule|Calendar", x)]
        material += c.get("books", [])
        if material:
            boxes.append(f'<div class="card"><h3>Course material</h3>{ul(material)}</div>')
        meet = []
        if c.get("meets"):
            meet.append(f'<b>Lecture:</b> {e(c["meets"])}' + (f', {e(c["room"])}' if c.get("room") else ""))
        meet += [e(x) for x in c.get("meetings_extra", [])]
        if c.get("terms"):
            meet += [f"<b>{e(k)}:</b> {e(v)}" for k, v in c["terms"][0]["meta"]]
        if meet:
            boxes.append('<div class="card"><h3>Meetings</h3>' + "".join(f"<p>{m}</p>" for m in meet) + "</div>")
        dates = ('<div class="notice">' + " · ".join(f"<b>{e(d)}</b> {e(w)}" for d, w in c["key"]) + "</div>") if c.get("key") else ""
        two = f'<div class="two">{"".join(boxes)}</div>' if boxes else ""
        main = f'<div class="sheet">{title}{notice_html}{dates}{two}{body}</div>'
    else:  # t107
        logistics = ""
        rows = []
        if c.get("meets"):
            rows.append(f'<p><b>Lectures:</b> {e(c["meets"])}' + (f', {e(c["room"])}' if c.get("room") else "") + "</p>")
        if key:
            rows.append(f'<p><b>Key dates:</b></p><div class="box">{key}</div>')
        if rows:
            logistics = f'<section id="logistics"><h2>Course logistics</h2>{"".join(rows)}</section>'
        announce = f'<section id="announcements"><h2>Announcements</h2><div class="box">{e(notice)}</div></section>' if notice else ""
        main = title + announce + logistics + body

    items = course_nav(c, secs)
    header = navbar(c["code"], f'{c["page"]}.html', [("All courses", "index.html")] + items)
    return document(f'{c["code"]} {c["title"]}', layout, header, main)


# ---------------------------------------------------------------- file listings

def files_page(slug):
    owner = BY_PAGE[FILE_OWNERS.get(slug, slug[: -len("-files")])]
    folder = ROOT / "files" / "repos" / slug[: -len("-files")]
    groups = {}
    for f in folder.rglob("*"):
        if f.is_file():
            rel = f.relative_to(folder)
            groups.setdefault(rel.parent.as_posix(), []).append(rel)
    body, jump = [], []
    for i, (name, files) in enumerate(sorted(groups.items(), key=lambda g: (g[0] != ".", natural(g[0])))):
        label = "Top level" if name == "." else name
        sid = f"g{i}"
        jump.append((label, f"#{sid}"))
        items = [link(f"files/repos/{folder.name}/{p.as_posix()}", p.name)
                 for p in sorted(files, key=lambda p: natural(p.name))]
        body.append(f'<section id="{sid}"><h2>{e(label)}</h2>{ul(items, "files")}</section>')
    nav = [("All courses", "index.html"), ("Course page", f'{owner["page"]}.html')]
    if len(jump) > 1:
        nav.append(("Folders", jump))
    main = (f'<div class="title"><h1>{e(owner["code"])}: course files</h1><p class="when">{e(owner["title"])}</p></div>'
            '<p class="muted">Handouts, lectures, notes and blank exams. Graded work, solutions and textbooks are not included.</p>'
            '<p><input class="filter" type="search" placeholder="Filter files by name" aria-label="Filter files by name"></p>'
            + "".join(body))
    return document(f'{owner["code"]} course files', "plainpage", navbar(owner["code"], f'{owner["page"]}.html', nav), main)


# ---------------------------------------------------------------- top pages

def course_card(c, extra=""):
    return (f'<a class="row" href="{c["page"]}.html"><b>{e(c["code"])}</b> · {e(c["title"])}'
            + (f'<span class="muted">{e(extra)}</span>' if extra else "") + "</a>")


def top_page(name, title, main):
    return document(title, "plainpage", navbar("Courses", "index.html", site_menus()), main)


def index_page():
    main = ('<div class="title"><h1>Courses</h1><p class="when">Abdon Morales · The University of Texas at Austin</p></div>')
    for term, courses in (("Fall 2026", FALL26), ("Summer 2026", SUMMER26)):
        main += f"<h2>{term}</h2>" + "".join(course_card(c) for c in courses)
    main += '<h2>Earlier terms</h2><p><a href="archive.html">Fall 2023 through Spring 2026</a></p>'
    return top_page("index", "Courses | Abdon Morales", main)


def instructor(c):
    for t in c.get("terms", [])[:1]:
        return " · ".join(v for k, v in t["meta"] if k in ("Instructor", "Meets"))
    return ""


def archive_page():
    main = ('<div class="title"><h1>Earlier courses</h1><p class="when">Fall 2023 to Spring 2026</p></div>')
    terms = []
    for c in EARLIER:
        for t in [x["term"] for x in c.get("terms", []) if not x.get("syllabus_only")] or [c["term"]]:
            if t not in terms:
                terms.append(t)
    order = {"Spring": 1, "Summer": 2, "Fall": 3}
    terms.sort(key=lambda t: (int(t.split()[1]), order[t.split()[0]]), reverse=True)
    for term in terms:
        main += f"<h2>{term}</h2>"
        for c in EARLIER:
            listed = {x["term"]: x for x in c.get("terms", []) if not x.get("syllabus_only")}
            if term in listed:
                info = " · ".join(v for k, v in listed[term]["meta"] if k in ("Instructor", "Meets"))
                main += course_card(c, info)
            elif c["term"] == term:
                main += course_card(c)
    if OTHER:
        main += "<h2>Other courses (term not confirmed)</h2>" + "".join(course_card(c, instructor(c)) for c in OTHER)
    return top_page("archive", "Earlier courses | Abdon Morales", main)


def calendar_page():
    months = {"Jun": 6, "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}
    main = '<div class="title"><h1>Calendar</h1><p class="when">Exam and project dates, Summer and Fall 2026</p></div>'
    for term, courses in (("Fall 2026", FALL26), ("Summer 2026", SUMMER26)):
        events = sorted(((months[d.split()[0]], int(d.split()[1].rstrip(",")), d, c, w)
                         for c in courses for d, w in c.get("key", [])), key=lambda x: x[:2])
        rows = "".join(f'<tr><td data-label="Date">{e(d)}</td><td data-label="Course">{link(c["page"] + ".html", c["code"])}</td>'
                       f'<td data-label="Event">{e(w)}</td></tr>' for _, _, d, c, w in events)
        main += (f'<h2>{term}</h2><div class="table-wrap"><table><thead><tr><th>Date</th><th>Course</th><th>Event</th></tr>'
                 f"</thead><tbody>{rows}</tbody></table></div>")
    return top_page("calendar", "Calendar | Abdon Morales", main)


def search_entry(name, page):
    title = html.unescape(re.search(r"<title>(.*?)</title>", page, re.S)[1])
    body = re.search(r"<main[^>]*>(.*?)<footer>", page, re.S)[1]
    text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())
    return {"u": name, "t": title, "x": text}


def main():
    pages = {"index.html": index_page(), "archive.html": archive_page(), "calendar.html": calendar_page()}
    for c in ALL:
        pages[f'{c["page"]}.html'] = course_page(c)
    for folder in sorted((ROOT / "files" / "repos").iterdir()):
        pages[f"{folder.name}-files.html"] = files_page(f"{folder.name}-files")
    for name, content in pages.items():
        (ROOT / name).write_text(content)
    for old in ROOT.glob("*.html"):
        if old.name not in pages:
            old.unlink()
    (ROOT / "search.json").write_text(json.dumps([search_entry(n, p) for n, p in pages.items()], ensure_ascii=False))
    print(len(pages), "pages")


if __name__ == "__main__":
    os.chdir(ROOT)
    main()
