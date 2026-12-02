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
RESUME = [
    ("Education", [
        ("St. Ambrose University", "Expected May 2030",
         "B.S. Mechanical Engineering  |  Davenport, Iowa",
         []),
        ("Pleasant Valley High School", "Graduated 2025",
         "Bettendorf, Iowa",
         ["3.6 GPA."]),
    ]),
    ("Projects", [
        ("4-Cylinder Engine", "SolidWorks", None,
         ["Modeled the pistons, piston rings, piston pins, connecting rods, rod caps, and "
          "crankshaft of a 4-cylinder engine.",
          "Built the parts into a working assembly, then produced an exploded view, a motion "
          "video, and detailed drawings."]),
        ("2D Platformer Game", "Python", None,
         ["Built a platformer where the player can run, jump, crouch, dash, wall climb, and "
          "wall jump.",
          "Added timers that make the controls feel responsive, and scaled the art up 5x for a "
          "pixel art look."]),
        ("Tic-tac-toe", "Python", None,
         ["Built a two-difficulty computer opponent: one plays at random, the other wins when it "
          "can, blocks when it has to, then takes the center and corners.",
          "Wrote the menu, the hover highlighting, and the results screen from scratch."]),
    ]),
    ("Work Experience", [
        ("Soccer Referee", "2023 - 2025, 2026 - Present",
         "US Soccer (USSF)  |  Quad Cities, IA",
         ["Refereed youth soccer games with a crew for 3 seasons. Enforced the rules and handled "
          "disputes with coaches and parents.",
          "Took a break for a year abroad and started again when I came home."]),
    ]),
    ("Activities", [
        ("Men's Soccer", "Fall 2026 - Present",
         "St. Ambrose University",
         ["Train and compete with the team while taking a full engineering course load."]),
    ]),
]

SKILLS = [
    ("CAD", "SolidWorks"),
    ("Programming", "Python"),
    ("Tools", "Git & GitHub"),
]

# ----------------------------------------------------------------- the layout

W, H = letter
M = 56                      # page margin
INK = HexColor("#111111")   # body text
SOFT = HexColor("#444444")  # dates and subtitles
RULE = HexColor("#999999")  # the hairline under each heading

BODY, LEAD = 10.5, 14.4     # bullet text size and line spacing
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
    y -= 14.5


def entry(title, date, subtitle, bullets, gap=11):
    global y
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(M, y, title)
    if date:
        c.setFont("Helvetica", 10)
        c.setFillColor(SOFT)
        c.drawRightString(W - M, y, date)
    y -= 13.5
    if subtitle:
        c.setFont("Helvetica-Oblique", 10)
        c.setFillColor(SOFT)
        c.drawString(M, y, subtitle)
        y -= 13.5
    for bullet in bullets:
        for i, line in enumerate(wrap(bullet, "Helvetica", BODY, W - M - (M + INDENT))):
            c.setFont("Helvetica", BODY)
            c.setFillColor(INK)
            if i == 0:
                c.drawString(M + 3, y, "•")
            c.drawString(M + INDENT, y, line)
            y -= LEAD
    y -= gap


header()
for name, entries in RESUME:
    heading(name)
    for i, (title, date, subtitle, bullets) in enumerate(entries):
        entry(title, date, subtitle, bullets, gap=11 if i < len(entries) - 1 else 15)

heading("Skills")
col = max(c.stringWidth(label + ":", "Helvetica-Bold", BODY) for label, _ in SKILLS) + 8
for label, value in SKILLS:
    c.setFont("Helvetica-Bold", BODY)
    c.setFillColor(INK)
    c.drawString(M, y, label + ":")
    c.setFont("Helvetica", BODY)
    c.drawString(M + col, y, value)
    y -= LEAD

c.save()
print("wrote", OUT)
print("bottom of the text sits at y =", round(y, 1), "(below 0 means it spilled to page 2)")
