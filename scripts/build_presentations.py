# /// script
# requires-python = ">=3.10"
# dependencies = ["reportlab==4.4.9"]
# ///
"""Regenerate both jury PDFs with `uv run --script scripts/build_presentations.py`.

Install the Noto Sans font family and Fontconfig for this optional export step.
The Sphinx site serves the checked-in PDFs directly.
"""

from pathlib import Path
import subprocess

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets"
OUT = ASSETS / "downloads/presentations"
W, H = 960, 540
INK, PAPER, RED = "#222724", "#F8F6F1", "#9B352A"
MUTED, LINE, TINT = "#546158", "#D3D7CD", "#DBE9DC"


def register_font(alias, family):
    path = subprocess.check_output(["fc-match", "-f", "%{file}", family], text=True)
    pdfmetrics.registerFont(TTFont(alias, path))


def build(language):
    def tr(russian, english):
        return russian if language == "ru" else english

    pdf = Canvas(str(OUT / f"{language}.pdf"), pagesize=(W, H), invariant=1,
                 lang=language, pageCompression=1)
    pdf.setAuthor("1Stankin")
    pdf.setTitle(tr("Smart Warehouse — адресное хранение", "Smart Warehouse — bin-level inventory"))
    pdf.setSubject(tr("Демонстрация складских операций", "Warehouse operations demonstration"))

    def box(x, y, width, height, colour):
        pdf.setFillColor(HexColor(colour))
        pdf.rect(x, H - y - height, width, height, stroke=0, fill=1)

    def text(x, y, value, size=16, face="Body", colour=INK):
        pdf.setFillColor(HexColor(colour))
        pdf.setFont(face, size)
        pdf.drawString(x, H - y, value)

    def paragraph(x, y, value, width, size=17, leading=24, colour=MUTED):
        line = ""
        for word in value.split():
            candidate = " ".join((line, word)).strip()
            if line and pdfmetrics.stringWidth(candidate, "Body", size) > width:
                text(x, y, line, size, colour=colour)
                y += leading
                line = word
            else:
                line = candidate
        text(x, y, line, size, colour=colour)

    def top(section, heading):
        box(0, 0, W, H, PAPER)
        text(46, 40, section, 14, "Bold", RED)
        text(44, 104, heading, 36, "Bold")

    def footer(number):
        box(46, 497, 868, 1, LINE)
        text(46, 521, "Smart Warehouse   /   1Stankin", 11, colour=MUTED)
        text(875, 521, f"{number} / 5", 11, colour=MUTED)
        pdf.showPage()

    # Cover. The two bin addresses and quantities are the actual demo result.
    box(0, 0, W, H, PAPER)
    box(605, 0, 355, H, INK)
    text(46, 53, "1Stankin    /    Hack iN Home 2026", 17, "Bold", RED)
    text(42, 221, "Smart", 70, "Bold")
    text(42, 305, "Warehouse", 70, "Bold")
    paragraph(47, 364, tr("Оператор выдаёт задание. Кладовщик видит адрес и количество на телефоне.",
                          "The operator assigns a warehouse task. The storekeeper sees the bin and quantity on a phone."),
              490, size=22, leading=32)
    for i, (address, qty) in enumerate((("A-1-1", 6), ("A-1-2", 1))):
        y = 93 + 174 * i
        box(640, y, 286, 145, TINT if i == 0 else "#F6C4B4")
        text(660, y + 34, address, 18, "Bold")
        text(656, y + 119, str(qty), 70, "Bold")
        text(729, y + 115, tr("ед.", "unit" if qty == 1 else "units"), 17)
    text(46, 501, tr("Адресное хранение на складе", "Bin-level warehouse inventory"), 15, colour=MUTED)
    pdf.showPage()

    # Architecture. Clients share one server and one inventory journal.
    top(tr("Устройство системы", "System architecture"),
        tr("Два клиента работают с одним складом", "Two clients share one warehouse"))
    clients = [
        (46, "Qt / C++", tr("Оператор создаёт задания, проверяет карту и журнал.",
                             "The operator creates tasks and checks the map and journal.")),
        (498, "Android / Kotlin", tr("Кладовщик открывает очередь и сверяет адрес, товар и количество.",
                                     "The storekeeper opens the queue and checks the bin, item and quantity.")),
    ]
    for x, name, description in clients:
        box(x, 146, 416, 106, "#E8E9E1")
        text(x + 18, 182, name, 23, "Bold")
        paragraph(x + 18, 211, description, 380, size=15, leading=21)
        box(x + 207, 252, 2, 26, MUTED)
    box(253, 276, 454, 2, MUTED)
    box(479, 276, 2, 26, MUTED)
    box(46, 302, 868, 124, INK)
    text(68, 353, "FastAPI + SQLite", 34, "Bold", PAPER)
    paragraph(70, 391, tr("Сервер проверяет операцию и записывает остатки и журнал в одной транзакции.",
                          "The server validates the operation and writes stock changes and the journal entry in one transaction."),
              800, size=16, colour=PAPER)
    footer(2)

    # One real screen from the desktop application, taken after the demo sequence.
    top(tr("Рабочее место оператора", "Operator desktop"),
        tr("Сколько товара лежит в ячейке?", "How much stock is in a bin?"))
    shot = ASSETS / "screenshots/desktop/warehouse-map.png"
    x, y, width = 46, 132, 555
    height = width * 900 / 1480
    box(x - 1, y - 1, width + 2, height + 2, LINE)
    pdf.drawImage(str(shot), x, H - y - height, width, height)
    text(628, 196, "A-1-2", 20, "Bold", RED)
    text(624, 283, "1", 72, "Bold")
    paragraph(626, 319, tr("единица питьевой воды после отбора", "unit of drinking water after picking"),
              264, size=20, leading=28, colour=INK)
    paragraph(626, 402, tr("На карте выберите ячейку, чтобы увидеть товар и фактический остаток.",
                           "Select the bin on the map to inspect its products and current stock."),
              267, size=15, leading=22)
    footer(3)

    # Column lengths encode quantities on the same 0–10 scale across steps.
    top(tr("Контрольный сценарий", "Demo sequence"),
        tr("Три операции с одним товаром", "Three operations on one product"))
    steps = [
        (tr("Размещение", "Putaway"), tr("10 в A-1-1", "10 into A-1-1"), 10, 0),
        (tr("Перемещение", "Transfer"), tr("4 из A-1-1 в A-1-2", "4 from A-1-1 to A-1-2"), 6, 4),
        (tr("Отбор", "Pick"), tr("3 из A-1-2", "3 from A-1-2"), 6, 1),
    ]
    for i, (name, action, first, second) in enumerate(steps):
        x = 46 + i * 295
        box(x, 148, 278, 235, "#E9EBE4")
        text(x + 16, 189, name, 23, "Bold")
        text(x + 16, 216, action, 15, colour=MUTED)
        for j, (address, qty, colour) in enumerate((("A-1-1", first, "#42745E"), ("A-1-2", second, RED))):
            y = 267 + j * 57
            text(x + 17, y, address, 15, "Bold")
            text(x + 217, y, str(qty), 21, "Bold")
            box(x + 17, y + 10, 240, 6, LINE)
            if qty:
                box(x + 17, y + 10, qty * 24, 6, colour)
    text(46, 437, tr("SKU-0001  ·  Вода питьевая", "SKU-0001  ·  Drinking water"), 20, "Bold")
    footer(4)

    top(tr("Результат проверки", "Verification"),
        tr("Что происходит при ошибке", "What happens when a check fails"))
    checks = [
        (tr("Код другого товара", "Another product's code"), tr("Отбор отклонён, задание остаётся открытым.", "The server rejects the pick and keeps the task open.")),
        (tr("Запросили 2, осталось 1", "Requested 2, only 1 left"), tr("Сервер сохраняет остатки 6 и 1.", "The bin counts stay at 6 and 1.")),
        (tr("Повторное подтверждение", "Repeated confirmation"), tr("В журнале по-прежнему три операции.", "The journal still contains exactly three operations.")),
    ]
    for i, (label, detail) in enumerate(checks):
        y = 158 + i * 61
        box(46, y - 15, 5, 23, RED)
        text(61, y + 1, label, 17, "Bold")
        text(417, y + 1, detail, 16)
        box(46, y + 24, 868, 1, LINE)
    box(46, 337, 868, 115, TINT)
    text(64, 372, tr("Проверенная версия Android", "Verified Android build"), 19, "Bold")
    paragraph(64, 403, tr("На телефоне доступен просмотр заданий. Подтверждение и ввод кода показаны на десктопе. Камера и голосовой запрос отсутствуют в этой сборке.",
                          "The phone displays tasks. Confirmation and code entry are shown on the desktop. Camera scanning and voice queries are unavailable in this build."),
              815, size=16, leading=23, colour=INK)
    footer(5)
    pdf.save()


if __name__ == "__main__":
    register_font("Body", "Noto Sans:style=Regular")
    register_font("Bold", "Noto Sans:style=Bold")
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("ru", "en"):
        build(lang)
