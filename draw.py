"""Draw the 5 December 2026 world-news board as one square PNG."""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAPER = (246, 240, 226)
CARD = (255, 252, 244)
INK = (24, 24, 24)
BODY = (52, 52, 52)
RED = (178, 30, 36)
BLUE = (22, 72, 122)
TEAL = (0, 104, 90)
GOLD = (182, 122, 16)
PURPLE = (92, 52, 120)
GREY = (96, 90, 78)
EDGE = (206, 197, 179)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, x, y, font, fill, width, leading=3):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + leading
    return y


def lead_card(draw, box, kicker, headline, body, accent):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=EDGE, width=2)
    draw.rectangle((x0, y0, x1, y0 + 9), fill=accent)
    draw.text((x0 + 14, y0 + 17), kicker, font=f(SANS_B, 12), fill=accent)
    y = wrap(draw, headline, x0 + 14, y0 + 37, f(SERIF_B, 27), INK, x1 - x0 - 28, 2)
    wrap(draw, body, x0 + 14, y + 5, f(SANS, 15), BODY, x1 - x0 - 28, 3)


def mid_card(draw, box, kicker, headline, body, accent):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=9, fill=CARD, outline=EDGE, width=2)
    draw.rectangle((x0, y0, x1, y0 + 7), fill=accent)
    draw.text((x0 + 11, y0 + 13), kicker, font=f(SANS_B, 11), fill=accent)
    y = wrap(draw, headline, x0 + 11, y0 + 30, f(SERIF_B, 19), INK, x1 - x0 - 22, 1)
    wrap(draw, body, x0 + 11, y + 4, f(SANS, 13), BODY, x1 - x0 - 22, 2)


def region_block(draw, box, title, items, accent):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=8, fill=CARD, outline=EDGE, width=1)
    draw.rectangle((x0, y0, x1, y0 + 24), fill=accent)
    draw.text((x0 + 10, y0 + 5), title, font=f(SANS_B, 12), fill=(255, 255, 255))
    y = y0 + 32
    for item in items:
        draw.text((x0 + 10, y), "-", font=f(SANS_B, 13), fill=accent)
        y = wrap(draw, item, x0 + 24, y, f(SANS, 13), BODY, x1 - x0 - 34, 2)
        y += 5
    return y


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)
    m = 28
    d.rectangle((m, 24, SIZE - m, 30), fill=RED)
    d.text((m, 40), "THE WORLD IN ONE IMAGE", font=f(SERIF_B, 44), fill=INK)
    d.text((m, 94), "Saturday, 5 December 2026  -  one day, one square, the whole planet",
           font=f(SANS_B, 16), fill=GREY)
    d.rectangle((m, 122, SIZE - m, 125), fill=INK)

    gap = 14
    col_w = (SIZE - 2 * m - 2 * gap) // 3
    y = 138
    leads = [
        ("RUSSIA", "Blast at nuclear research centre kills five",
         "An explosion at the Sarov weapons research centre killed five people. "
         "Officials say the blast is contained and poses no further danger.", RED),
        ("STRAIT OF HORMUZ", "US F-16 goes down, pilot rescued",
         "A US fighter jet crashed near the strait; a drone boat pulled the pilot "
         "from the water off Oman as Gulf tensions climbed again.", BLUE),
        ("CHINA", "Fujian tunnel truck fire kills 26",
         "A semi-trailer caught fire inside a highway tunnel in Fujian province "
         "on Friday evening. State media put the death toll at 26.", TEAL),
    ]
    for i, (k, h, b, a) in enumerate(leads):
        x = m + i * (col_w + gap)
        lead_card(d, (x, y, x + col_w, y + 212), k, h, b, a)

    y += 212 + gap
    mid_w = (SIZE - 2 * m - 3 * gap) // 4
    mids = [
        ("UKRAINE", "Russian strikes kill two in Kyiv",
         "Evening attacks wounded at least eleven more, as the EU released "
         "EUR 1.8bn in defence financing for Ukraine.", RED),
        ("UNITED STATES", "Jobs stall, tech slides",
         "Payrolls fell by 6,000 in November; a Nvidia-led sell-off dragged "
         "the Nasdaq down 2.4%.", BLUE),
        ("PAKISTAN", "Separatists seize 30 at Reko Diq mine",
         "Hostages at the copper-gold site include at least two Australians.", GOLD),
        ("INDONESIA", "Papua unrest leaves 62 dead",
         "Police called the week of violence across the region one of its "
         "deadliest clashes.", PURPLE),
    ]
    for i, (k, h, b, a) in enumerate(mids):
        x = m + i * (mid_w + gap)
        mid_card(d, (x, y, x + mid_w, y + 168), k, h, b, a)

    y += 168 + gap
    regions = [
        ("EUROPE", [
            "Christine Lagarde elected next chair of the World Economic Forum.",
            "London and Paris deny a 'fake call'; Moscow summons their envoys.",
            "Belgium's coalition returns to budget talks on Monday.",
            "MI6 chief warns on AI risks and Russian sabotage.",
        ], BLUE),
        ("AMERICAS", [
            "Fort Hood shooter Nidal Hasan executed by firing squad, the first US military execution since 1961.",
            "John Bolton jailed for six months over classified documents.",
            "Mike Waltz named White House press secretary.",
            "Leaflets dropped over Havana call for elections in Cuba.",
        ], RED),
        ("ASIA-PACIFIC", [
            "China's Tianwen-2 samples asteroid Kamoalewa, the smallest body ever sampled.",
            "China fires a water cannon at a Philippine coast guard ship in the South China Sea.",
            "New Zealand recount upholds a close Labour victory.",
            "Nepal's flood death toll passes 5,000.",
        ], TEAL),
        ("MIDDLE EAST & AFRICA", [
            "Gambia votes as President Barrow seeks a third term.",
            "At least 23 migrants die off Tunisia, including four children.",
            "Africa's Ebola outbreak tops 12,500 cases, Africa CDC says.",
            "A $40-a-year HIV prevention shot reaches Zambia.",
        ], GOLD),
        ("SCIENCE & HEALTH", [
            "US measles cases reach about 6,943 in 2026, triple last year's total.",
            "Post-quantum cryptography announcements spark a security panic.",
            "Bitcoin slides toward a three-year low on encryption fears.",
            "OECD projects global growth of 3.2% in 2026.",
        ], PURPLE),
        ("IN BRIEF", [
            "Putin set to skip the Trump-hosted G20 summit in Florida.",
            "Saudi Arabia lowers January oil prices for Asia.",
            "A Texas standoff leaves four deputies shot; the suspect is dead.",
            "Wall Street prepares to launch overnight share trading.",
        ], GREY),
    ]
    block_h = 196
    for i, (title, items, accent) in enumerate(regions):
        row, col = divmod(i, 3)
        x = m + col * (col_w + gap)
        yy = y + row * (block_h + gap)
        region_block(d, (x, yy, x + col_w, yy + block_h), title, items, accent)

    strip_y = SIZE - 64
    d.rectangle((m, strip_y, SIZE - m, strip_y + 40), fill=INK)
    strip = ("S&P 500 7,297 -1.5%  ·  Nasdaq 24,187 -2.4%  ·  Nikkei 59,945 -2.7%  ·  "
             "Hang Seng 22,273 -1.2%  ·  Brent $91.63  ·  Gold $3,783")
    tw = d.textlength(strip, font=f(SANS_B, 13))
    d.text(((SIZE - tw) / 2, strip_y + 12), strip, font=f(SANS_B, 13), fill=(255, 255, 255))

    img.save("entry.png")
    print("entry.png written")


if __name__ == "__main__":
    main()
