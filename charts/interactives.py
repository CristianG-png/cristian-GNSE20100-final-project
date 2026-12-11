"""Charts for the essay.

Every number below is copied from a published source,None of it is raw data as
the original studies do not release individual-level records. Captions on the
visualizations will note when I make a simplifying assumption.
"""
import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

TEAL = "#0b436e"
ORANGE = "#e66100"
LIGHT_TEAL = "#8fc7c3"
GRAY = "#d9d9d9"

# ---------------------------------------------------------------------------
# 1. Face study and base rates
# ---------------------------------------------------------------------------
# Wang & Kosinski (2018), Journal of Personality and Social Psychology.
# Accuracy of telling a gay person from a straight person, 
# study compared 1 photo and 5 photo accuracy.
FACE_ACCURACY = {
    "Men": {"One photo": 81, "Five photos": 91},
    "Women": {"One photo": 71, "Five photos": 83},
}
# CDC/NCHS, National Health Statistics Reports No. 88 (NSFG 2011-2013),
# adults 18-44, Table 3.
NSFG_IDENTITY = {
    "Men": {"gay": 1.9, "bisexual": 2.0, "straight": 95.1},
    "Women": {"gay": 1.3, "bisexual": 5.5, "straight": 92.3},
}
# Gallup (Feb 2026 release, 2025 data): share of US adults identifying LGBTQIA+.
# LGBTQIA+ does not mean gay, but this statistic represents the most generous
# reading of the sutdy's findings
GALLUP_LATEST = 9.0

CORRECT_FLAG = "Correctly flagged as gay"
FALSE_FLAG = "Wrongly flagged (actually straight)"
MISSED = "Gay, but missed"
CLEARED = "Straight, correctly cleared"
ORDER = [CORRECT_FLAG, FALSE_FLAG, MISSED, CLEARED]
COLORS = [TEAL, ORANGE, LIGHT_TEAL, GRAY]


def base_rate_interactive() -> None:
    """1,000 people, one test. Answers the question of how
    often a 'gay' flag actually right."""
    st.markdown("##### Try it: how good is the face-reading test results, really?")
    c1, c2, c3 = st.columns(3)
    sex = c1.radio("Who is being scanned?", ["Men", "Women"])
    photos = c2.radio("How many photos per person?", ["One photo", "Five photos"])

    ident = NSFG_IDENTITY[sex]
    base_options = {
        f"Identify as specifically gay or lesbian ({ident['gay']}%)": ident["gay"],
        f"Identify as gay, lesbian or bisexual "
        f"({ident['gay'] + ident['bisexual']:.1f}%)": ident["gay"] + ident["bisexual"],
        f"All US adults identifying as LGBTQIA+ (not just sexuality, so this is a very generous option), from Gallup ({GALLUP_LATEST:.0f}%)": GALLUP_LATEST,
    }
    choice = c3.radio("Who counts as gay?", list(base_options), index=1)
    share = base_options[choice]
    accuracy = FACE_ACCURACY[sex][photos]

    n = 1000
    gay = round(n * share / 100)
    straight = n - gay
    true_pos = round(gay * accuracy / 100)
    false_pos = round(straight * (100 - accuracy) / 100)
    missed = gay - true_pos
    cleared = straight - false_pos
    flagged = true_pos + false_pos

    labels = (
        [CORRECT_FLAG] * true_pos + [FALSE_FLAG] * false_pos
        + [MISSED] * missed + [CLEARED] * cleared
    )
    cols = 40
    df = pd.DataFrame({
        "group": labels,
        "x": [i % cols for i in range(n)],
        "y": [i // cols for i in range(n)],
    })
    chart = (
        alt.Chart(df)
        .mark_square(size=45)
        .encode(
            x=alt.X("x:O", axis=None),
            y=alt.Y("y:O", axis=None, sort="ascending"),
            color=alt.Color(
                "group:N",
                scale=alt.Scale(domain=ORDER, range=COLORS),
                legend=alt.Legend(title=None, orient="bottom", columns=2, labelLimit=400),
            ),
            tooltip=["group:N"],
        )
        .properties(height=300)
        .configure_view(strokeWidth=0)
    )
    st.altair_chart(chart, width="stretch")

    right = true_pos / flagged if flagged else 0
    st.markdown(
        f"**Out of {n:,} {sex.lower()}, {gay} are gay by this definition. The "
        f"{accuracy}%-accurate test flags {flagged}. Only {true_pos} of them "
        f"({right:.0%}) are actually gay.**"
    )
    st.caption(
        "Each square is one person. Accuracy is from Wang & Kosinski (2018); "
        "the share who are gay is from the CDC's National Survey of Family "
        "Growth (2011-13, adults 18-44) and Gallup (2025). The study reported "
        "accuracy at telling apart one gay and one straight person, so "
        f"treating {accuracy}% as a hit rate for everyone is a simplification."
    )


# ---------------------------------------------------------------------------
# 2. Gallup trend
# ---------------------------------------------------------------------------
# Gallup annual releases, share of US adults identifying as LGBT / LGBTQIA+.
# 2018-2019 are missing and no 2022 figure was stated in the releases used.
GALLUP_SERIES = {
    2012: 3.5, 2013: 3.6, 2014: 3.7, 2015: 3.9, 2016: 4.1, 2017: 4.5,
    2020: 5.6, 2021: 7.1, 2023: 7.6, 2024: 9.3, 2025: 9.0,
}
# 2025 release, by age group ("3% or less" for 50 and older).
GALLUP_AGE = [("Under 30", 23.0), ("30 to 49", 10.0), ("50 and older", 3.0)]


def gallup_trend() -> None:
    """How many Americans say they are LGBTQ+, year by year."""
    df = pd.DataFrame({"year": list(GALLUP_SERIES), "pct": list(GALLUP_SERIES.values())})
    line = (
        alt.Chart(df)
        .mark_line(color=TEAL, strokeDash=[4, 3])
        .encode(x=alt.X("year:Q", axis=alt.Axis(format="d", title=None, tickMinStep=1),
                        scale=alt.Scale(domain=[2011.5, 2025.5], zero=False)),
                y=alt.Y("pct:Q", title="% of US adults who identify as LGBTQ+",
                        scale=alt.Scale(domain=[0, 11])))
    )
    pts = (
        alt.Chart(df)
        .mark_point(color=TEAL, filled=True, size=70)
        .encode(x="year:Q", y="pct:Q", tooltip=["year:Q", "pct:Q"])
    )
    labels = (
        alt.Chart(df)
        .mark_text(dy=-12, color=TEAL, fontSize=11)
        .encode(x="year:Q", y="pct:Q", text=alt.Text("pct:Q", format=".1f"))
    )
    marker = pd.DataFrame({"year": [2020], "note": ["Gallup changed its question"]})
    change = alt.Chart(marker).mark_rule(color="#888", strokeDash=[2, 3]).encode(x="year:Q")
    note = (
        alt.Chart(marker)
        .mark_text(align="right", dx=-5, dy=-95, color="#666", fontSize=11)
        .encode(x="year:Q", text="note:N")
    )
    st.altair_chart((change + note + line + pts + labels).properties(height=280),
                    width="stretch")

    age = pd.DataFrame(GALLUP_AGE, columns=["age", "pct"])
    bars = (
        alt.Chart(age)
        .mark_bar(color=TEAL)
        .encode(
            y=alt.Y("age:N", sort=None, title=None),
            x=alt.X("pct:Q", title="% identifying as LGBTQ+, 2025",
                    scale=alt.Scale(domain=[0, 25])),
            tooltip=["age:N", "pct:Q"],
        )
    )
    txt = bars.mark_text(align="left", dx=4, color="#333").encode(
        text=alt.Text("pct:Q", format=".0f"))
    st.altair_chart((bars + txt).properties(height=140), width="stretch")
    st.caption(
        "Source: Gallup's annual releases (2012 to 2025; phone polls of "
        "roughly 12,000 to 15,000 adults in recent years). Gallup did not "
        "measure this in 2018 or 2019, and no 2022 figure was stated in the "
        "releases used, so the dashed line crosses those gaps. For adults 50 "
        "and older Gallup reports only '3% or less'."
    )


# ---------------------------------------------------------------------------
# 3. Identity vs. attraction vs. behavior (CDC NSFG)
# ---------------------------------------------------------------------------
# CDC/NCHS, National Health Statistics Reports No. 88 (Jan 2016), NSFG
# 2011-2013, adults 18-44, figures from the report's summary and Tables 2-3.
def nsfg_definitions() -> None:
    rows = []
    for sex, ident, only_opp, contact in [
        ("Women", NSFG_IDENTITY["Women"], 81.0, 17.4),
        ("Men", NSFG_IDENTITY["Men"], 92.1, 6.2),
    ]:
        rows += [
            (sex, "Identify as gay, lesbian or bisexual", ident["gay"] + ident["bisexual"]),
            (sex, "Attracted to anyone other than 'only the opposite sex'", 100 - only_opp),
            (sex, "Any same-sex sexual contact, ever", contact),
        ]
    df = pd.DataFrame(rows, columns=["sex", "measure", "pct"])
    base = alt.Chart(df).encode(
        y=alt.Y("measure:N", title=None, sort=None,
                axis=alt.Axis(labelLimit=320, labelFontSize=12)),
        yOffset=alt.YOffset("sex:N", sort=["Women", "Men"]),
        color=alt.Color("sex:N", sort=["Women", "Men"],
                        scale=alt.Scale(domain=["Women", "Men"],
                                        range=["#4c78a8", "#f58518"]),
                        legend=alt.Legend(title=None, orient="bottom")),
    )
    bars = base.mark_bar().encode(
        x=alt.X("pct:Q", title="% of US adults aged 18 to 44",
                scale=alt.Scale(domain=[0, 24])),
        tooltip=["sex:N", "measure:N", alt.Tooltip("pct:Q", format=".1f")],
    )
    txt = base.mark_text(align="left", dx=4, fontSize=11).encode(
        x="pct:Q", text=alt.Text("pct:Q", format=".1f"))
    st.altair_chart((bars + txt).properties(height=250), width="stretch")
    st.caption(
        "Source: CDC National Survey of Family Growth, 2011 to 2013. "
        "'Attracted to anyone other than only the opposite sex' is 100 minus "
        "the share who said 'only the opposite sex', so it also includes "
        "people who answered 'not sure'. The CDC defines same-sex contact "
        "differently for the two groups: for women it includes oral sex or "
        "any sexual experience with a woman, and for men it means oral or "
        "anal sex with a man. So the third set of bars is not directly "
        "comparable between women and men."
    )


# ---------------------------------------------------------------------------
# 4. Gene study: what one of the five significant variants actually does
# ---------------------------------------------------------------------------
# Ganna et al. (2019), Science 365, UK Biobank men. The paper gives
# this as an example: men with the GT genotype at rs34730029 reported ever
# having had a same-sex partner 4.0% of the time, versus 3.6% for men with the
# TT genotype. All five genome-wide significant variants had small effects.
# Per 1,000 men: 36 with genotype TT, 40 with genotype GT (3.6% vs 4.0%).
GANNA_PER_1000 = {"TT": 36, "GT": 40}


def ganna_example() -> None:
    """Two grids of 1,000 men each. The only difference is four squares."""
    n, cols = 1000, 40
    order = np.random.default_rng(7).permutation(n)   # fixed scatter of "who"
    base_ids = set(order[:GANNA_PER_1000["TT"]])
    extra_ids = set(order[GANNA_PER_1000["TT"]:GANNA_PER_1000["GT"]])
    rows = []
    for geno, count in GANNA_PER_1000.items():
        panel = f"Genotype {geno}: {count} of 1,000"
        for i in range(n):
            if i in base_ids:
                kind = "Reported a same-sex partner"
            elif geno == "GT" and i in extra_ids:
                kind = "Extra with this genotype"
            else:
                kind = "Did not"
            rows.append({"panel": panel, "kind": kind, "x": i % cols, "y": i // cols})
    df = pd.DataFrame(rows)
    chart = (
        alt.Chart(df)
        .mark_square(size=34)
        .encode(
            x=alt.X("x:O", axis=None),
            y=alt.Y("y:O", axis=None, sort="ascending"),
            color=alt.Color(
                "kind:N",
                scale=alt.Scale(
                    domain=["Reported a same-sex partner", "Extra with this genotype", "Did not"],
                    range=[TEAL, ORANGE, GRAY]),
                legend=alt.Legend(title=None, orient="bottom", labelLimit=400)),
            column=alt.Column("panel:N", title=None,
                              sort=[f"Genotype {g}: {c} of 1,000" for g, c in GANNA_PER_1000.items()],
                              header=alt.Header(labelFontSize=13, labelOrient="top")),
            tooltip=["kind:N"],
        )
        .properties(width=250, height=230)
        .configure_view(strokeWidth=0)
    )
    st.altair_chart(chart)
    st.caption(
        "Each square is one man: 1,000 men with each genotype of one of the "
        "five significant variants (rs34730029) in the UK Biobank data from "
        "Ganna et al. (2019), Science 365. Of men with genotype TT, 3.6% "
        "reported ever having had a same-sex partner, against 4.0% of men with "
        "genotype GT. The four orange squares are that gap. The paper reports "
        "that all five variants had similarly small effects."
    )
