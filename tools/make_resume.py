"""Regenerate the one-page resume PDF.

    pip install reportlab
    python tools/make_resume.py

Writes assets/Roman-Krzmarzick-Resume.pdf, which resume.html embeds.
Edit the text in RESUME below, re-run, commit, push.

Plain black-and-white layout on purpose: centered name, a rule under each
section heading, bold job/project titles with the date on the right. A
recruiter should be able to scan it in a few seconds and it survives being
printed or run through an applicant tracking system.
"""
import os

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "Roman-Krzmarzick-Resume.pdf")

# ---------------------------------------------------------------- the content

NAME = "Roman Krzmarzick"
CONTACT = [
    "Bettendorf, Iowa  |  (563) 370-1673  |  romankrzmarzick@gmail.com",
    "github.com/romankrzmarzick  |  linkedin.com/in/roman-krzmarzick-969500424",
]

# Each section is (heading, [entries]); each entry is
# (title, date, subtitle, [bullets]). Use None for a field you don't need.
# Move a section by moving its tuple. ("Skills", []) is a placeholder that
# prints the SKILLS list below, so Skills can sit anywhere in the order.
#
# Written for federal (USAJOBS) applications: every job carries the employer,
# the month and year it started and ended, and the hours worked per week.
# Acronyms are spelled out the first time. Keep it that way.
RESUME = [
    ("Education", [
        ("St. Ambrose University", "August 2026 - Expected May 2030",
         "Bachelor of Science, Mechanical Engineering  |  Davenport, Iowa  |  "
         "GPA: 3.91 / 4.0",
         []),
        ("Pleasant Valley High School", "Graduated May 2025",
         "Bettendorf, Iowa  |  GPA: 3.6 / 4.0",
         []),
    ]),
    ("Skills", []),
    ("Projects", [
        ("Coffee Sales Dashboard", "December 2026",
         "Microsoft Excel",
         ["Pulled customer and product details into 1,000 order rows with XLOOKUP and "
          "INDEX/MATCH.",
          "Built pivot charts for sales by month, country, and top customer, filtered with "
          "slicers and a timeline."]),
        ("Four-Cylinder Engine Assembly", "September - October 2026",
         "SolidWorks computer-aided design",
         ["Modeled the pistons, piston rings, piston pins, connecting rods, rod caps, and "
          "crankshaft.",
          "Put the parts together into a working assembly so the crankshaft turns and drives "
          "the pistons, then checked that no parts ran into each other.",
          "Made drawings with full dimensions and section views, an exploded view, and a "
          "video of the engine running."]),
        ("2D Game", "April - June 2026",
         "Python",
         ["Taught myself Python by building a 1,000 line game from scratch.",
          "Split the code into separate, testable modules for input, physics, collision, "
          "and drawing.",
          "Tracked down timing and collision bugs by isolating each one and tracing it "
          "through the code."]),
    ]),
    ("Work Experience", [
        ("Assistant Referee (Linesman)",
         "August 2023 - May 2025, September 2026 - Present",
         "United States Soccer Federation (US Soccer)  |  Quad Cities, Iowa  |  "
         "3 to 4 hours per week, seasonal",
         ["Run the line at youth matches as part of the officiating crew, calling offside and "
          "out of play.",
          "Apply the rule book during live play and explain calls to coaches and parents to keep "
          "disagreements from growing."]),
    ]),
    ("Extracurriculars", [
        ("Men's Soccer", "August 2026 - Present",
         "St. Ambrose University  |  Davenport, Iowa",
         ["Play varsity soccer while carrying a full engineering course load."]),
        ("Lived Abroad", "July 2025 - May 2026",
         "Prague, Czech Republic",
         ["Lived on my own for a year between high school and college. Played club soccer for "
          "Admira Praha and attended Czech language school during the week."]),
    ]),
]

SKILLS = [
    ("Computer-aided design", "SolidWorks"),
    ("Programming", "Python, MATLAB"),
    ("Spreadsheets", "Microsoft Excel"),
]

# ----------------------------------------------------------------- the layout

W, H = letter
M = 48                      # page margin
INK = HexColor("#111111")   # body text
SOFT = HexColor("#444444")  # dates and subtitles
RULE = HexColor("#999999")  # the hairline under each heading

BODY, LEAD = 10.2, 13.7     # bullet text size and line spacing
INDENT = 13                 # how far bullet text sits from the margin

c = canvas.Canvas(OUT, pagesize=letter)
c.setTitle("Roman Krzmarzick - Resume")
c.setAuthor("Roman Krzmarzick")
c.setSubject("Resume")
y = H - 52


def wrap(text, font, size, width):
    """Split text into lines that fit inside `width`."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if c.stringWidth(trial, font, size) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def header():
    global y
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 22)
    c.drawCentredString(W / 2, y, NAME)
    y -= 18
    c.setFont("Helvetica", 10)
    c.setFillColor(SOFT)
    for line in CONTACT:
        c.drawCentredString(W / 2, y, line)
        y -= 12.5
    y -= 4
    c.setStrokeColor(INK)
    c.setLineWidth(1)
    c.line(M, y, W - M, y)
    y -= 19


def heading(title):
    global y
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(M, y, title.upper())
    y -= 4.5
    c.setStrokeColor(RULE)
    c.setLineWidth(0.6)
    c.line(M, y, W - M, y)
    y -= 13.5


def entry(title, date, subtitle, bullets, gap=9.5):
    global y
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(M, y, title)
    if date:
        c.setFont("Helvetica", 10)
        c.setFillColor(SOFT)
        c.drawRightString(W - M, y, date)
    y -= 13
    if subtitle:
        c.setFont("Helvetica-Oblique", 10)
        c.setFillColor(SOFT)
        c.drawString(M, y, subtitle)
        y -= 13
    for bullet in bullets:
        for i, line in enumerate(wrap(bullet, "Helvetica", BODY, W - M - (M + INDENT))):
            c.setFont("Helvetica", BODY)
            c.setFillColor(INK)
            if i == 0:
                c.drawString(M + 3, y, "•")
            c.drawString(M + INDENT, y, line)
            y -= LEAD
    y -= gap


def skills_block(gap=13):
    """One bold label per line with its values in a second column."""
    global y
    col = max(c.stringWidth(label + ":", "Helvetica-Bold", BODY) for label, _ in SKILLS) + 8
    for label, value in SKILLS:
        c.setFont("Helvetica-Bold", BODY)
        c.setFillColor(INK)
        c.drawString(M, y, label + ":")
        c.setFont("Helvetica", BODY)
        c.drawString(M + col, y, value)
        y -= LEAD
    y -= gap


header()
for name, entries in RESUME:
    heading(name)
    if name == "Skills":
        skills_block()
        continue
    for i, (title, date, subtitle, bullets) in enumerate(entries):
        entry(title, date, subtitle, bullets, gap=9.5 if i < len(entries) - 1 else 13)

c.save()
print("wrote", OUT)
print("bottom of the text sits at y =", round(y, 1), "(below 0 means it spilled to page 2)")

# Stamp the new PDF's fingerprint into content.js so browsers fetch this
# version instead of showing a cached copy of the old one.
import hashlib
import re

# Fingerprint the text, not the PDF bytes: reportlab stamps a timestamp into
# every file, so hashing the bytes would churn on runs that changed nothing.
stamp = hashlib.md5(repr((NAME, CONTACT, RESUME, SKILLS)).encode("utf-8")).hexdigest()[:8]
content = os.path.join(ROOT, "assets", "js", "content.js")
text = open(content, encoding="utf-8").read()
new_text, hits = re.subn(
    r'pdf: "assets/Roman-Krzmarzick-Resume\.pdf(?:\?v=[0-9a-f]+)?"',
    'pdf: "assets/Roman-Krzmarzick-Resume.pdf?v=' + stamp + '"',
    text,
)
if hits and new_text != text:
    open(content, "w", encoding="utf-8", newline="\n").write(new_text)
    print("stamped content.js with ?v=" + stamp)
elif hits:
    print("content.js already at ?v=" + stamp)
else:
    print("WARNING: could not find the pdf line in content.js")
