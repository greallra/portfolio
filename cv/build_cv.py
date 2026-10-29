"""Builds the CV PDF with ReportLab. Usage: python cv/build_cv.py <output.pdf>"""

import sys

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    KeepTogether, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)
from reportlab.platypus.flowables import HRFlowable

NAVY = HexColor("#1F3A5F")
INK = HexColor("#1A1A1A")
GREY = HexColor("#6B7280")
RULE = HexColor("#D9DDE3")
MARGIN = 48

NAME = "Ronan Greally"
TITLE = "Full Stack Engineer"

# --- Content -----------------------------------------------------------------

CONTACT = "Dublin, Ireland · Greallra@tcd.ie · +353 87 924 9887"
LINKS = [
    ("linkedin.com/in/ronan-greally", "https://www.linkedin.com/in/ronan-greally"),
    ("github.com/greallra", "https://github.com/greallra"),
]

PROFILE = (
    "Full Stack Engineer with 6+ years building scalable fintech, enterprise and SaaS platforms across Ireland "
    "and Europe. Deep expertise in React, TypeScript and modern frontend architecture, with backend experience in "
    "Node.js, Python/Django and PostgreSQL. Track record delivering complex financial systems, reusable component "
    "libraries, role-based platforms and data-heavy applications in agile teams, and shipping my own apps to the "
    "App Store. Comfortable owning architecture decisions end to end, from database schema to production UI."
)

SKILLS = [
    ("Frontend", "React, React Native, TypeScript, JavaScript, Next.js, Vue.js, Nuxt.js, Expo, Vite, HTML5, CSS3, "
                 "Tailwind CSS, Shadcn UI"),
    ("Backend & Data", "Node.js, Express, Python, Django, REST APIs, Supabase, PostgreSQL, AWS RDS, SQL"),
    ("State & Forms", "TanStack Query, Zustand, React Hook Form, Zod"),
    ("Testing", "Vitest, React Testing Library, MSW"),
    ("UI & Visualisation", "Storybook, AG Grid, Recharts, Three.js, A-Frame, Figma"),
    ("CI/CD & Cloud", "AWS, Azure, Netlify, Vercel, Docker, CI/CD pipelines"),
    ("Tooling & Practice", "Git, Agile, Component-Driven Development"),
]

EXPERIENCE = [
    {
        "role": "Full Stack Engineer", "company": "Restday", "period": "May 2026 - Present",
        "location": "Dublin, Ireland",
        "points": [
            "Led development of the MVP for Restday, a wellness recovery platform based on the Burnout Assessment "
            "Tool (BAT), taking it from concept to launch.",
            "Developed a React Native (Expo) application backed by Supabase, using PostgreSQL, authentication and "
            "Row Level Security to secure sensitive health data.",
            "Implemented onboarding, authentication, BAT assessments, personalised recovery profiles, daily recovery "
            "plans, journaling, progress tracking and safety escalation flows.",
            "Designed the backend database schema and migrations, and defined secure handling policies for health data.",
            "Drove product design and UX in Figma alongside engineering delivery.",
        ],
        "stack": "React Native, Expo, TypeScript, Supabase, PostgreSQL, Tailwind CSS, Vercel, Figma",
    },
    {
        "role": "Full Stack Developer (Contract)", "company": "Flip Lingoes", "period": "Jun 2026",
        "location": "Remote",
        "points": [
            "Built and maintained web applications in Python and Django, delivering REST APIs and backend services.",
            "Designed and optimised PostgreSQL schemas and SQL queries; containerised applications with Docker.",
            "Worked directly with stakeholders to scope and ship features to deadline, covering testing, bug fixing "
            "and deployment.",
        ],
        "stack": "Python, Django, PostgreSQL, Docker, REST APIs, Git",
    },
    {
        "role": "Full Stack Developer (Contract)", "company": "Xace", "period": "Nov 2025 - May 2026",
        "location": "London, UK",
        "points": [
            "Redeveloped a banking platform in React, TypeScript, Node.js and Vite, migrating legacy functionality "
            "onto the new stack.",
            "Built frontend and backend features across transaction workflows, dashboards and reporting, including "
            "REST APIs in Node.js.",
            "Designed AWS RDS SQL databases and implemented role-based access control across the platform.",
            "Established a Storybook component library to standardise UI across teams.",
            "Wrote unit and integration tests with Vitest and React Testing Library, using MSW for API mocking.",
        ],
        "stack": "React, TypeScript, Node.js, Express, AWS RDS, SQL, Vite, Storybook, Vitest, React Testing Library, MSW",
    },
    {
        "role": "React Developer", "company": "FinanceFair", "period": "Sep 2024 - Nov 2025",
        "location": "Dublin, Ireland",
        "points": [
            "Led frontend architecture for banking platforms, establishing a scalable React structure and reusable "
            "UI systems.",
            "Built advanced data tables, payment workflows and secure file upload/download.",
            "Created reporting dashboards with Recharts and delivered a reusable Shadcn UI component set.",
        ],
        "stack": "React, TypeScript, Vite, Tailwind CSS, Shadcn UI, Zustand, TanStack Query, React Hook Form, Zod, Vitest",
    },
    {
        "role": "Vue.js Developer", "company": "Engage XR", "period": "Sep 2023 - Sep 2024",
        "location": "Waterford, Ireland",
        "points": [
            "Built enterprise applications supporting over 100,000 users, including event management features.",
            "Implemented dashboards, forms, data tables and payment workflows in Vue and Nuxt.",
            "Created reusable components and contributed to the shared Storybook design system.",
        ],
        "stack": "Vue.js, Nuxt.js, Storybook, AG Grid",
    },
    {
        "role": "Full Stack Developer", "company": "Davra", "period": "Feb 2021 - Sep 2023",
        "location": "Dublin, Ireland",
        "points": [
            "Developed a virtual events platform and its administration portal.",
            "Implemented 3D interaction and spatial audio using Three.js and A-Frame, optimising rendering performance.",
        ],
        "stack": "Vue.js, Three.js, A-Frame, JavaScript",
    },
    {
        "role": "React Developer", "company": "Snapsea", "period": "Jun 2020 - Feb 2021", "location": "Remote",
        "points": [
            "Developed features for an Instagram content rights platform, including media galleries and video playback.",
            "Integrated REST APIs and improved UX and scalability.",
        ],
    },
    {
        "role": "Frontend Developer Intern", "company": "Open Litter Map", "period": "Nov 2019 - Jun 2020",
        "location": "Cork, Ireland",
        "points": [
            "Built frontend features in Vue.js with mapping functionality using Leaflet, and a responsive UI with Bulma.",
        ],
    },
]

PROJECTS = [
    ("Vocab Frog", "iOS app", "https://apps.apple.com/ie/app/vocab-frog/id6803961515",
     "Gamified vocabulary app taking learners through the CEFR levels from A1 to C2, with speech, haptics and "
     "in-app purchases.",
     "React Native, Expo, TypeScript, TanStack Query, Sentry"),
    ("Lingovibes", "iOS app", "https://apps.apple.com/us/app/lingovibes/id6783851194",
     "Language app teaching the slang, idioms and expressions native speakers use every day.",
     "React Native, Expo, TypeScript, NativeWind, TanStack Query, i18next"),
    ("Restday", "Web & mobile", "https://www.restday.ie/",
     "8-week burnout recovery programme, designed and built from concept to launch.",
     "React Native, Expo, Supabase, PostgreSQL"),
]

EDUCATION = [
    ("Higher Diploma in Web & Cloud Development", "Dublin Business School, Dublin"),
    ("MA in Audiovisual Translation", "Universidad Europea, Madrid"),
    ("BA in Spanish & Italian", "Trinity College Dublin"),
]

ADDITIONAL = [
    ("Work authorisation", "Ireland and EU"),
    ("Availability", "Contract or permanent; remote, hybrid or on-site"),
    ("Working style", "Agile, distributed teams"),
    ("Interests", "Sports, languages, music (releasing as "
                  '<link href="https://open.spotify.com/artist/2MgFNBYN5vfrWSolISQljO" color="#1F3A5F">'
                  "El Pooch</link> on Spotify)"),
]

# --- Styles ------------------------------------------------------------------

def style(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9, leading=12.5, textColor=INK)
    return ParagraphStyle(name, **{**base, **kw})

S_NAME = style("name", fontName="Helvetica-Bold", fontSize=26, leading=30, textColor=NAVY)
S_TITLE = style("title", fontSize=12, leading=15, textColor=GREY)
S_CONTACT = style("contact", fontSize=8.5, leading=12, textColor=GREY)
S_SECTION = style("section", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=NAVY)
S_BODY = style("body", alignment=4)
S_LABEL = style("label", fontName="Helvetica-Bold", textColor=NAVY)
S_JOB = style("job", fontName="Helvetica-Bold", fontSize=10, leading=13)
S_DATE = style("date", fontSize=8.5, textColor=GREY, alignment=TA_RIGHT)
S_META = style("meta", fontSize=8.5, leading=11, textColor=GREY)
S_STACK = style("stack", fontName="Helvetica-Oblique", fontSize=8, leading=11, textColor=GREY)
S_EDU = style("edu", fontName="Helvetica-Bold")
S_SCHOOL = style("school", textColor=GREY)

WIDTH = A4[0] - 2 * MARGIN - 12  # frame has 6pt padding each side


def section(title):
    return [
        Spacer(1, 10),
        Paragraph(title.upper(), S_SECTION),
        HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=3, spaceAfter=7),
    ]


def heading_row(left, right):
    t = Table([[Paragraph(left, S_JOB), Paragraph(right, S_DATE)]], colWidths=[WIDTH * 0.72, WIDTH * 0.28])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0)]))
    return t


def label_table(rows, label_width=110, value_style=S_BODY):
    data = [[Paragraph(a, S_LABEL), Paragraph(b, value_style)] for a, b in rows]
    t = Table(data, colWidths=[label_width, WIDTH - label_width])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1.5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    return t


def bullets(points):
    return ListFlowable(
        [ListItem(Paragraph(p, S_BODY), leftIndent=11) for p in points],
        bulletType="bullet", start="▪", bulletFontSize=6, bulletColor=INK, leftIndent=11, bulletOffsetY=-1.5,
    )


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(MARGIN + 6, 26, f"{NAME}  |  {TITLE}")
    canvas.drawRightString(A4[0] - MARGIN - 6, 26, f"Page {doc.page}")
    canvas.restoreState()


def build(out):
    story = [
        Paragraph(NAME, S_NAME),
        Paragraph(TITLE, S_TITLE),
        Spacer(1, 4),
        Paragraph(CONTACT, S_CONTACT),
        Paragraph(" · ".join(f'<link href="{u}" color="#1F3A5F">{t}</link>' for t, u in LINKS), S_CONTACT),
        HRFlowable(width="100%", thickness=1.6, color=NAVY, spaceBefore=8, spaceAfter=2),
    ]

    story += section("Profile") + [Paragraph(PROFILE, S_BODY)]
    story += section("Core Skills") + [label_table(SKILLS)]

    story += section("Experience")
    for job in EXPERIENCE:
        block = [heading_row(f"{job['role']}, {job['company']}", job["period"]),
                 Paragraph(job["location"], S_META), Spacer(1, 3), bullets(job["points"])]
        if job.get("stack"):
            block += [Spacer(1, 1), Paragraph(job["stack"], S_STACK)]
        story += [KeepTogether(block), Spacer(1, 8)]

    story += section("Projects")
    for name, kind, url, desc, stack in PROJECTS:
        link = f'<link href="{url}" color="#1F3A5F">{url.split("//")[1].rstrip("/")}</link>'
        story += [KeepTogether([heading_row(f"{name} <font name='Helvetica' color='#6B7280'>· {kind}</font>", ""),
                                Paragraph(desc, S_BODY), Paragraph(link, S_META),
                                Paragraph(stack, S_STACK)]), Spacer(1, 6)]

    story += section("Education")
    story += [label_table([(d, s) for d, s in EDUCATION], label_width=WIDTH * 0.52, value_style=S_SCHOOL)]
    story += section("Additional Information") + [label_table(ADDITIONAL)]

    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN, topMargin=44,
                            bottomMargin=48, title=f"{NAME} - CV", author=NAME, subject="Curriculum Vitae")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    build(sys.argv[1])
