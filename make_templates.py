"""Generate the free downloadable templates into assets/templates/.

Run:  python make_templates.py      (needs openpyxl, python-docx, Pillow)
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).parent
OUT = ROOT / "assets" / "templates"
BRAND = "Free template by CC Creative Labs · cclabs.space · CC PREVIS generates this automatically from your screenplay"

INK, AMBER, PALE, LINE = "1A1712", "F3A23E", "FFF4E5", "D9CDBD"
thin = Side(style="thin", color=LINE)
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
HEAD_FILL, BAND_FILL = PatternFill("solid", fgColor=INK), PatternFill("solid", fgColor=PALE)
WRAP = Alignment(wrap_text=True, vertical="top")

SHOTS = [
    ("2A", "24mm", "Wide establishing", "Leela sits upright on the cot, eyes closed, as villagers crowd the room."),
    ("2B", "35mm", "Slow track", "The Priest enters with his Assistant; the villagers part to let him through."),
    ("2C", "50mm", "Over the shoulder", "Over the Priest's shoulder, Leela sits blank and still."),
    ("2D", "75mm", "Static MCU", "The Priest studies her. His confidence hides a growing fear."),
    ("2J", "28mm", "Locked camera", "VFX master: every vessel shoots upward, hangs in the air, then crashes."),
]


def sheet(wb, title, heading, sub, cols, rows=(), blank=25, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    n = len(cols)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n)
    ws["A1"] = heading
    ws["A1"].font = Font(name="Arial", size=18, bold=True, color=INK)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n)
    ws["A2"] = sub
    ws["A2"].font = Font(name="Arial", size=10, color="7A6F62")
    ws.row_dimensions[1].height = 30
    for i, (name, width) in enumerate(cols, 1):
        c = ws.cell(row=4, column=i, value=name)
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        c.fill, c.border = HEAD_FILL, BOX
        c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[4].height = 26
    r = 5
    for row in rows:
        for i, v in enumerate(row, 1):
            c = ws.cell(row=r, column=i, value=v)
            c.font, c.border, c.alignment, c.fill = Font(name="Arial", size=10, color="5C5247", italic=True), BOX, WRAP, BAND_FILL
        r += 1
    for _ in range(blank):
        for i in range(1, n + 1):
            c = ws.cell(row=r, column=i)
            c.border, c.alignment = BOX, WRAP
            c.font = Font(name="Arial", size=10)
        r += 1
    ws.cell(row=r + 1, column=1, value=BRAND).font = Font(name="Arial", size=9, color=AMBER, bold=True)
    ws.freeze_panes = "A5"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "4:4"
    return ws, r


def kv_block(ws, start_row, pairs, col=1, width=2):
    for k, (label, value) in enumerate(pairs):
        a = ws.cell(row=start_row + k, column=col, value=label)
        a.font, a.fill, a.border = Font(name="Arial", size=10, bold=True, color=INK), BAND_FILL, BOX
        b = ws.cell(row=start_row + k, column=col + 1, value=value)
        b.font, b.border = Font(name="Arial", size=10), BOX
        if width > 1:
            ws.merge_cells(start_row=start_row + k, start_column=col + 1, end_row=start_row + k, end_column=col + width)


def call_sheet():
    wb = Workbook()
    ws = wb.active
    ws.title = "Call sheet"
    ws.merge_cells("A1:H1"); ws["A1"] = "CALL SHEET"; ws["A1"].font = Font(name="Arial", size=22, bold=True, color=INK)
    ws.merge_cells("A2:H2"); ws["A2"] = "Production title · Day __ of __ · Date"; ws["A2"].font = Font(name="Arial", size=11, color="7A6F62")
    for i, w in enumerate([18, 22, 16, 16, 18, 16, 16, 22], 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    kv_block(ws, 4, [("Director", ""), ("Producer", ""), ("1st AD", ""), ("Production office", "")], col=1, width=2)
    kv_block(ws, 4, [("Crew call", "06:00"), ("Shooting call", "07:30"), ("Lunch", "13:00"), ("Est. wrap", "19:00")], col=4, width=1)
    kv_block(ws, 4, [("Weather", ""), ("Sunrise / sunset", ""), ("Nearest hospital", ""), ("Emergency contact", "")], col=6, width=3)

    def table(r, title, cols, ex, blank):
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
        t = ws.cell(row=r, column=1, value=title); t.font = Font(name="Arial", size=12, bold=True, color=AMBER)
        for i, c in enumerate(cols, 1):
            h = ws.cell(row=r + 1, column=i, value=c); h.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); h.fill, h.border = HEAD_FILL, BOX
        rr = r + 2
        for row in ex + [[""] * len(cols)] * blank:
            for i, v in enumerate(row, 1):
                c = ws.cell(row=rr, column=i, value=v); c.border, c.alignment = BOX, WRAP
                c.font = Font(name="Arial", size=10, italic=bool(v), color="5C5247" if v else "000000")
            rr += 1
        return rr + 1

    r = table(10, "SCHEDULE", ["Time", "Scene", "Set / description", "D/N", "Pages", "Cast", "Location", "Notes"],
              [["07:30", "39", "INT. Leela's house — ritual", "N", "2 3/8", "1, 2, 3", "Sileru village set", "VFX shot 2J"]], 7)
    r = table(r, "CAST", ["#", "Character", "Actor", "Pick-up", "HMU", "On set", "Wardrobe", "Notes"],
              [["1", "Leela", "", "05:30", "06:00", "07:15", "Look A", "Continuity: hair loose"]], 7)
    r = table(r, "CREW", ["Department", "Name", "Role", "Call", "Phone", "", "", "Notes"], [["Camera", "", "DOP", "06:00", "", "", "", ""]], 10)
    r = table(r, "SPECIAL REQUIREMENTS", ["Department", "Item", "Scene", "Qty", "Responsible", "", "", "Notes"],
              [["Props", "Brass puja plate, ritual vessels", "39", "1 set", "Art dept", "", "", "Rig for VFX lift"]], 5)
    ws.cell(row=r + 1, column=1, value=BRAND).font = Font(name="Arial", size=9, bold=True, color=AMBER)
    ws.page_setup.orientation = "portrait"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(OUT / "cc-call-sheet-template.xlsx")


def shot_list():
    wb = Workbook()
    ws, _ = sheet(wb, "Shot list", "SHOT LIST", "Production · Scene · Location · Shoot day",
                  [("Shot", 8), ("Scene", 8), ("Size / angle", 16), ("Lens", 10), ("Movement", 18), ("Action / description", 50),
                   ("Cast", 14), ("VFX", 8), ("Est. time", 10), ("Done", 8)],
                  [(s, "39", "", lens, mv, act, "", "Yes" if s == "2J" else "", "", "") for s, lens, mv, act in SHOTS], blank=40, first=True)
    for col, opts in (("H", '"Yes,No"'), ("J", '"✓,✗"')):
        dv = DataValidation(type="list", formula1=opts, allow_blank=True); ws.add_data_validation(dv); dv.add(f"{col}5:{col}60")
    wb.save(OUT / "cc-shot-list-template.xlsx")


def breakdown():
    wb = Workbook()
    ws, _ = sheet(wb, "Breakdown", "SCRIPT BREAKDOWN SHEET", "One row per scene · colour-code elements by department",
                  [("Scene", 8), ("Int/Ext", 9), ("Set", 22), ("D/N", 7), ("Pages", 8), ("Synopsis", 34), ("Cast", 16), ("Extras", 12),
                   ("Props", 20), ("Costume", 16), ("HMU", 14), ("Stunts", 12), ("VFX", 16), ("Vehicles", 12), ("Sound / music", 14), ("Special equip.", 16)],
                  [("39", "INT", "Leela's house", "N", "2 3/8", "The Priest performs a ritual; the vessels rise and crash.", "Leela, Priest, Assistant",
                    "30 villagers", "Brass plate, vessels, lamp, incense", "Ritual saree", "Turmeric, kumkum", "", "Vessel lift (2J)", "", "Udukkai, chanting", "Smoke machine")],
                  blank=40, first=True)
    wb.save(OUT / "cc-script-breakdown-template.xlsx")


def budget():
    wb = Workbook()
    ws, end = sheet(wb, "Budget", "FILM BUDGET", "Scene-by-scene and department totals · amounts in your currency",
                    [("Code", 8), ("Department", 22), ("Line item", 34), ("Scene(s)", 12), ("Qty", 8), ("Unit", 10), ("Rate", 12), ("Days", 8), ("Total", 14), ("Notes", 30)],
                    [], blank=0, first=True)
    lines = [("1000", "Above the line", "Director"), ("1100", "Above the line", "Lead cast"), ("2000", "Production", "Camera package"),
             ("2100", "Production", "Lighting and grip"), ("2200", "Production", "Art department and props"), ("2300", "Production", "Costume and HMU"),
             ("2400", "Production", "Locations and permits"), ("2500", "Production", "Crew"), ("2600", "Production", "Catering and transport"),
             ("3000", "Post", "Editing"), ("3100", "Post", "Sound and music"), ("3200", "Post", "VFX / AFX shots"), ("3300", "Post", "Colour grade"),
             ("4000", "Other", "Insurance"), ("4100", "Other", "Contingency (10%)")]
    r = 5
    for code, dept, item in lines + [("", "", "")] * 15:
        vals = [code, dept, item, "", "", "", "", "", f"=IF(E{r}=\"\",\"\",E{r}*G{r}*MAX(1,H{r}))", ""]
        for i, v in enumerate(vals, 1):
            c = ws.cell(row=r, column=i, value=v); c.border, c.alignment, c.font = BOX, WRAP, Font(name="Arial", size=10)
            if i in (7, 9): c.number_format = "#,##0"
        r += 1
    ws.cell(row=r, column=8, value="TOTAL").font = Font(name="Arial", bold=True)
    t = ws.cell(row=r, column=9, value=f"=SUM(I5:I{r - 1})"); t.font = Font(name="Arial", bold=True, color=INK); t.fill = PatternFill("solid", fgColor=AMBER); t.number_format = "#,##0"
    ws.cell(row=r + 2, column=1, value=BRAND).font = Font(name="Arial", size=9, bold=True, color=AMBER)
    wb.save(OUT / "cc-film-budget-template.xlsx")


def resume():
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt, RGBColor, Cm

    d = Document()
    for s in d.sections:
        s.top_margin = s.bottom_margin = Cm(1.6); s.left_margin = s.right_margin = Cm(1.9)
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)

    def p(text, size=10.5, bold=False, color=None, after=2, align=None):
        para = d.add_paragraph(); run = para.add_run(text); run.bold = bold; run.font.size = Pt(size)
        if color: run.font.color.rgb = RGBColor.from_string(color)
        para.paragraph_format.space_after = Pt(after)
        if align: para.alignment = align
        return para

    def section(t):
        para = p(t.upper(), 11, True, "B8752A", after=3); para.paragraph_format.space_before = Pt(10)

    def bullet(t):
        para = d.add_paragraph(t, style="List Bullet"); para.paragraph_format.space_after = Pt(1)

    p("YOUR NAME", 20, True, "1A1712", after=0)
    p("Target role title  |  City, Country  |  +91 00000 00000  |  you@email.com  |  linkedin.com/in/you", 9.5, color="5C5247", after=6)
    section("Summary")
    p("Two or three lines: years of experience, your core skill set, and the result you are best known for. Use the exact job title from the roles you are applying to.")
    section("Skills")
    p("Skill one · Skill two · Skill three · Tool one · Tool two · Certification  (copy keywords from the job description)")
    section("Experience")
    for job in ("Job title — Company, City", "Job title — Company, City"):
        p(job, 11, True, after=0); p("Month YYYY – Present", 9.5, color="7A6F62", after=2)
        for b in ("Start with an action verb, then the result with a number: Cut report time by 40% by automating X.",
                  "One achievement per bullet. Mirror the keywords used in the job post.",
                  "Three to five bullets for recent roles, one or two for older ones."):
            bullet(b)
    section("Education")
    p("Degree, Subject — University, Year", after=0)
    section("Projects / certifications")
    bullet("Project name: what you built, the tools used and the outcome.")
    p("", after=8)
    p("ATS tips: keep this single-column layout, use standard headings, save as .docx or a text-based PDF, and avoid tables, text boxes, images and icons.",
      8.5, color="7A6F62", after=1)
    p("Free template by CC Consultancy · cclabs.space/consultancy — we write your resume and apply to up to 100 matching jobs a day.", 8.5, True, "B8752A")
    d.save(OUT / "cc-ats-resume-template.docx")


def storyboard():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 3508, 2480  # A4 landscape at 300 dpi
    f = lambda s, b=False: ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf" if b else r"C:\Windows\Fonts\arial.ttf", s)
    pages = []
    for n in range(1, 5):
        im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
        d.text((150, 110), "STORYBOARD", font=f(70, True), fill="#1A1712")
        d.text((150, 200), "Production ______________________   Scene ______   Page %d" % n, font=f(40), fill="#5C5247")
        cols, rows, gx, gy = 3, 2, 150, 330
        cw = (W - 2 * gx - 2 * 80) // cols
        fh = int(cw * 9 / 16)
        for r in range(rows):
            for c in range(cols):
                x = gx + c * (cw + 80); y = gy + r * (fh + 420)
                d.rectangle((x, y, x + cw, y + fh), outline="#1A1712", width=5)
                d.text((x, y + fh + 24), "Shot ____    Lens ____    Size ________", font=f(34), fill="#1A1712")
                for k in range(3):
                    yy = y + fh + 110 + k * 80
                    d.line((x, yy + 50, x + cw, yy + 50), fill="#D9CDBD", width=3)
                d.text((x, y + fh + 100), "Action / camera move", font=f(26), fill="#9A8F82")
        d.text((150, H - 120), BRAND, font=f(32, True), fill="#C57E2E")
        pages.append(im)
    pages[0].save(OUT / "cc-storyboard-template.pdf", save_all=True, append_images=pages[1:], resolution=300)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for fn in (call_sheet, shot_list, breakdown, budget, resume, storyboard):
        fn()
    for p in sorted(OUT.iterdir()):
        print(p.name, p.stat().st_size // 1024, "KB")
