#!/usr/bin/env python3
"""Render the front page of THE WORLD TODAY — Saturday 5 December 2026.

Draws a 1024x1024 newspaper front page with seven verified stories and
writes entry.png next to this script. Pure Pillow, no network, fully
deterministic: same fonts, same text, same bytes on every run.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (158, 24, 24)
GREY = (90, 86, 78)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; return y just below last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    """Draw wrapped headline; return y just below last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text, size=15):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + size + 6


def story(draw, x, y, w, kick, head, body, head_size=23, head_lead=28,
          body_size=13, body_lead=18):
    """One column story: red kicker, serif headline, sans body.
    Returns y just below the body."""
    y = kicker(draw, x, y, kick)
    y = headline(draw, x, y, head, font(SERIF_B, head_size), w, head_lead)
    y += 4
    y = para(draw, x, y, body, font(SANS, body_size), w, body_lead)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    title = font(SERIF_B, 86)
    d.text((W / 2, 26), "THE WORLD TODAY", font=title, fill=INK,
           anchor="ma")
    rule(d, MARGIN, 132, W - MARGIN, 3)
    date_f = font(SANS_B, 15)
    d.text((MARGIN, 142), "SATURDAY 5 DECEMBER 2026", font=date_f, fill=INK)
    d.text((W - MARGIN, 142), "WORLD EDITION  •  No. 339", font=date_f,
           fill=INK, anchor="ra")
    rule(d, MARGIN, 168, W - MARGIN, 1)
    rule(d, MARGIN, 172, W - MARGIN, 3)

    # ---- Lead story: Fort Hood firing squad, TODAY ----
    y = 190
    y = kicker(d, MARGIN, y, "FIRING SQUAD TODAY  —  FORT HOOD, TEXAS", 16)
    y = headline(d, MARGIN, y,
                 "FIRST U.S. MILITARY EXECUTION SINCE 1961 SET FOR 1 P.M. TODAY",
                 font(SERIF_B, 38), CW, 46)
    y += 6
    lead_body = (
        "Nidal Hasan, the gunman who killed 13 people at Fort Hood in 2009, "
        "is scheduled to be executed by firing squad at 1 p.m. Central Time "
        "today — the first U.S. military execution since 1961 and the first "
        "by firing squad since World War II. The U.S. Supreme Court declined "
        "on Friday to stop it."
    )
    col_w = (CW - 20) // 2
    lines = wrap(d, lead_body, font(SANS, 15), col_w)
    half = (len(lines) + 1) // 2
    left = " ".join(lines[:half])
    right = " ".join(lines[half:])
    # Re-wrap each half so columns stay even and full.
    left_lines = wrap(d, left, font(SANS, 15), col_w)
    right_lines = wrap(d, right, font(SANS, 15), col_w)
    ly = y
    for line in left_lines:
        d.text((MARGIN, ly), line, font=font(SANS, 15), fill=INK)
        ly += 19
    ry = y
    for line in right_lines:
        d.text((MARGIN + col_w + 20, ry), line, font=font(SANS, 15),
               fill=INK)
        ry += 19
    y = max(ly, ry) + 8
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 14

    # ---- Bitcoin band ----
    band_top = y
    y = kicker(d, MARGIN, y, "MARKETS  —  EARLY SATURDAY", 15)
    y = headline(d, MARGIN, y, "BITCOIN ROUT DEEPENS",
                 font(SERIF_B, 34), 590, 40)
    y += 4
    btc_body = (
        "Bitcoin slid to about $43,918 early on Saturday, down roughly 16.9% "
        "in a day and below $50,000 for the first time since August 2024. It "
        "is the worst week since the FTX collapse of November 2022, and more "
        "than 60% below its October 2025 record above $126,000."
    )
    y = para(d, MARGIN, y, btc_body, font(SANS, 14), 590, 19)
    band_bottom = max(y, band_top + 148)
    # Right-hand price panel.
    px0, px1 = 668, W - MARGIN
    d.rectangle([px0, band_top, px1, band_bottom], outline=INK, width=2)
    d.text(((px0 + px1) / 2, band_top + 14), "$43,918",
           font=font(SERIF_B, 56), fill=RED, anchor="ma")
    d.text(((px0 + px1) / 2, band_top + 84), "▼ 16.9% IN A DAY",
           font=font(SANS_B, 17), fill=INK, anchor="ma")
    d.text(((px0 + px1) / 2, band_top + 112), "WORST WEEK SINCE FTX",
           font=font(SANS_B, 14), fill=GREY, anchor="ma")
    y = band_bottom + 12
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 14

    # ---- Three-column row ----
    col_w3 = (CW - 40) // 3
    x2 = MARGIN + col_w3 + 20
    x3 = MARGIN + 2 * (col_w3 + 20)
    y3 = y
    end1 = story(d, MARGIN, y3, col_w3,
                 "HAVANA",
                 "MYSTERY PLANE DROPS LEAFLETS OVER HAVANA",
                 "A low-flying mystery plane scattered leaflets calling for "
                 "freedom over Havana on Friday morning, scrambling Cuban "
                 "fighter jets. President Miguel Díaz-Canel condemned a "
                 "'flagrant violation of Cuban airspace'.",
                 head_size=22, head_lead=27, body_size=13, body_lead=17)
    end2 = story(d, x2, y3, col_w3,
                 "GREENBELT, MARYLAND",
                 "BOLTON JAILED FOR SIX MONTHS",
                 "Former Trump national security adviser John Bolton, 78, was "
                 "sentenced on Friday to six months in prison and a $2.25 "
                 "million fine for mishandling classified information. "
                 "Prosecutors had sought five years.",
                 head_size=22, head_lead=27, body_size=13, body_lead=17)
    end3 = story(d, x3, y3, col_w3,
                 "SAROV, RUSSIA",
                 "BLAST AT NUCLEAR ARMS CENTRE KILLS FIVE",
                 "An explosion and fire at Russia's closed nuclear weapons "
                 "research centre in Sarov killed five workers. Officials "
                 "said the blast was not at a nuclear facility and there is "
                 "no radiation risk.",
                 head_size=22, head_lead=27, body_size=13, body_lead=17)
    y = max(end1, end2, end3) + 10
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 14

    # ---- Two-column row ----
    col_w2 = (CW - 20) // 2
    x2b = MARGIN + col_w2 + 20
    end4 = story(d, MARGIN, y, col_w2,
                 "PAPUA, INDONESIA",
                 "PAPUA TOLL RISES TO 62",
                 "At least 62 people have been killed — 39 in Wamena — and "
                 "69 injured, with more than 11,100 displaced, in unrest in "
                 "Papua since 1 December, Indonesian police said.",
                 head_size=26, head_lead=31, body_size=14, body_lead=19)
    end5 = story(d, x2b, y, col_w2,
                 "BUCKINGHAM PALACE",
                 "KING CHARLES SETS OUT AI CHARTER",
                 "King Charles III launched the 'Dumfries House Principles' — "
                 "a ten-point framework for responsible AI — at Buckingham "
                 "Palace with the heads of Google DeepMind, Nvidia, OpenAI "
                 "and Anthropic. 'We have little time to lose,' he said.",
                 head_size=26, head_lead=31, body_size=14, body_lead=19)
    y = max(end4, end5) + 12

    # ---- Footer ----
    rule(d, MARGIN, y, W - MARGIN, 1)
    foot = font(SANS, 11)
    d.text((W / 2, y + 8),
           "Sources: USA Today  •  Reuters  •  AP  •  CNN  •  The Wall Street "
           "Journal  •  The Guardian  •  Al Jazeera  •  The Times",
           font=foot, fill=GREY, anchor="ma")
    d.text((W / 2, y + 26),
           "THE WORLD TODAY  —  SATURDAY 5 DECEMBER 2026  —  WORLD EDITION",
           font=font(SANS_B, 10), fill=GREY, anchor="ma")
    assert y + 42 < H, "footer overflow"

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
