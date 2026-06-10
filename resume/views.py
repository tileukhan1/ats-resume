from io import BytesIO

from django.http import HttpResponse
from django.shortcuts import render
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

from .forms import ResumeForm


def index(request):
    if request.method == "POST":
        form = ResumeForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            cv_text = generate_cv(data)

            links = []
            if data.get("linkedin_url", "").strip():
                links.append({"label": "LinkedIn", "url": data["linkedin_url"].strip()})
            if data.get("github_url", "").strip():
                links.append({"label": "GitHub", "url": data["github_url"].strip()})
            if data.get("portfolio_url", "").strip():
                links.append({"label": "Portfolio", "url": data["portfolio_url"].strip()})

            request.session["cv_text"] = cv_text
            request.session["candidate_name"] = data["full_name"]
            request.session["cv_links"] = links

            # Split header (name + contact + links) from body for structured display
            raw_lines = cv_text.splitlines()
            body_start = 0
            for idx, line in enumerate(raw_lines):
                if not line.strip():
                    body_start = idx + 1
                    break
            cv_body = "\n".join(raw_lines[body_start:])

            contact_parts = [data["email"], data["phone"], data["location"]]
            contact_line = " | ".join(p for p in contact_parts if p)

            return render(request, "resume/result.html", {
                "cv_text": cv_text,
                "cv_body": cv_body,
                "candidate_name": data["full_name"].upper(),
                "contact_line": contact_line,
                "links": links,
            })
    else:
        form = ResumeForm()

    return render(request, "resume/index.html", {"form": form})


def download_txt(request):
    cv_text = request.session.get("cv_text", "")
    name = request.session.get("candidate_name", "resume").replace(" ", "_")
    response = HttpResponse(cv_text, content_type="text/plain; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{name}_ATS_Resume.txt"'
    return response


def download_pdf(request):
    cv_text = request.session.get("cv_text", "")
    name = request.session.get("candidate_name", "resume")
    links = request.session.get("cv_links", [])
    pdf_bytes = _build_pdf(cv_text, links)
    filename = name.replace(" ", "_") + "_ATS_Resume.pdf"
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


# ── PDF builder ────────────────────────────────────────────────────────────────

_SECTION_HEADERS = {
    "PROFESSIONAL SUMMARY", "EXPERIENCE", "EDUCATION",
    "SKILLS", "PROJECTS", "CERTIFICATIONS",
}


def _build_pdf(cv_text: str, links=None) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )

    name_style = ParagraphStyle("Name",
        fontName="Helvetica-Bold", fontSize=16,
        alignment=TA_CENTER, spaceAfter=6)
    contact_style = ParagraphStyle("Contact",
        fontName="Helvetica", fontSize=10,
        alignment=TA_CENTER, spaceAfter=4, textColor=colors.HexColor("#374151"))
    links_style = ParagraphStyle("Links",
        fontName="Helvetica", fontSize=10,
        alignment=TA_CENTER, spaceAfter=8, textColor=colors.HexColor("#374151"))
    header_style = ParagraphStyle("Header",
        fontName="Helvetica-Bold", fontSize=11,
        alignment=TA_LEFT, spaceBefore=10, spaceAfter=2,
        textColor=colors.HexColor("#1d4ed8"))
    job_style = ParagraphStyle("Job",
        fontName="Helvetica-Bold", fontSize=10,
        alignment=TA_LEFT, spaceAfter=2)
    bullet_style = ParagraphStyle("Bullet",
        fontName="Helvetica", fontSize=10,
        alignment=TA_LEFT, spaceAfter=1, leftIndent=12, leading=14)
    body_style = ParagraphStyle("Body",
        fontName="Helvetica", fontSize=10,
        alignment=TA_LEFT, spaceAfter=2, leading=14)

    lines = cv_text.splitlines()

    # Collect header block (all non-empty lines before the first blank line)
    header_block = []
    body_start = 0
    for idx, line in enumerate(lines):
        if not line.strip():
            body_start = idx + 1
            break
        header_block.append(line.strip())

    story = []
    if header_block:
        story.append(Paragraph(header_block[0], name_style))
    if len(header_block) > 1:
        story.append(Paragraph(header_block[1], contact_style))
    if links:
        parts = [f'<a href="{l["url"]}" color="#1d4ed8">{l["label"]}</a>' for l in links]
        story.append(Paragraph(" | ".join(parts), links_style))
    elif len(header_block) > 2:
        story.append(Paragraph(header_block[2], links_style))

    for line in lines[body_start:]:
        stripped = line.strip()

        if not stripped:
            story.append(Spacer(1, 4))
            continue

        if stripped in _SECTION_HEADERS:
            story.append(Paragraph(stripped, header_style))
            story.append(HRFlowable(width="100%", thickness=0.5,
                                    color=colors.HexColor("#93c5fd"), spaceAfter=4))
            continue

        if stripped.startswith("•"):
            story.append(Paragraph(stripped, bullet_style))
            continue

        # Lines with | are job/edu headers — bold them
        if "|" in stripped:
            story.append(Paragraph(stripped, job_style))
            continue

        story.append(Paragraph(stripped, body_style))

    doc.build(story)
    return buffer.getvalue()


# ── ATS rules applied in pure Python ──────────────────────────────────────────

_ACTION_VERBS = {
    "built", "developed", "designed", "created", "implemented", "delivered",
    "managed", "led", "optimized", "reduced", "increased", "improved",
    "maintained", "deployed", "integrated", "automated", "streamlined",
    "collaborated", "architected", "engineered", "established", "launched",
    "migrated", "refactored", "tested", "wrote", "analyzed", "supported",
    "resolved", "fixed", "enhanced", "contributed", "reviewed", "mentored",
    "coordinated", "configured", "monitored", "documented", "trained",
    "spearheaded", "accelerated", "expanded", "generated", "handled",
}


def _starts_with_action_verb(text: str) -> bool:
    first = text.lstrip("•-– \t").split()[0].lower().rstrip(".,;:") if text.strip() else ""
    return first in _ACTION_VERBS or first.endswith("ed")


def _format_bullet(raw_line: str) -> str:
    line = raw_line.strip().lstrip("•-– \t")
    if not line:
        return ""
    if not _starts_with_action_verb(line):
        line = f"Developed {line[0].lower()}{line[1:]}"
    return f"• {line[0].upper()}{line[1:]}"


def _format_bullets(raw: str) -> str:
    return "\n".join(
        b for b in (_format_bullet(l) for l in raw.splitlines()) if b
    )


def _professional_summary(data: dict) -> str:
    target = data.get("target_job_title", "Software Developer")
    skills = [s.strip() for s in data.get("technical_skills", "").split(",") if s.strip()]
    top_skills = ", ".join(skills[:4]) if skills else "software development"
    tools = [t.strip() for t in data.get("tools", "").split(",") if t.strip()]
    tools_str = f" and {', '.join(tools[:2])}" if tools else ""
    return (
        f"Results-driven {target} with hands-on experience in {top_skills}{tools_str}. "
        f"Proven ability to build scalable, maintainable applications and collaborate effectively "
        f"within agile development teams. Passionate about clean code and continuous improvement."
    )


def generate_cv(data: dict) -> str:
    out = []

    out.append(data["full_name"].upper())
    contact_parts = [data["email"], data["phone"], data["location"]]
    out.append(" | ".join(p for p in contact_parts if p))
    links = " | ".join(filter(None, [
        data.get("linkedin_url", "").strip(),
        data.get("github_url", "").strip(),
        data.get("portfolio_url", "").strip(),
    ]))
    if links:
        out.append(links)
    out.append("")

    out.append("PROFESSIONAL SUMMARY")
    custom_summary = data.get("professional_summary", "").strip()
    out.append(custom_summary if custom_summary else _professional_summary(data))
    out.append("")

    out.append("EXPERIENCE")
    out.append("")
    for n in (1, 2, 3):
        title = data.get(f"exp{n}_title", "").strip()
        company = data.get(f"exp{n}_company", "").strip()
        if not title or not company:
            continue
        start = data.get(f"exp{n}_start", "").strip()
        end = data.get(f"exp{n}_end", "").strip()
        loc = data.get(f"exp{n}_location", "").strip()
        loc_str = f" | {loc}" if loc else ""
        out.append(f"{title} | {company}{loc_str} | {start} – {end}")
        bullets_raw = data.get(f"exp{n}_bullets", "").strip()
        if bullets_raw:
            out.append(_format_bullets(bullets_raw))
        out.append("")

    out.append("EDUCATION")
    out.append("")
    for n in (1, 2):
        school = data.get(f"edu{n}_school", "").strip()
        degree = data.get(f"edu{n}_degree", "").strip()
        if not school or not degree:
            continue
        field = data.get(f"edu{n}_field", "").strip()
        year = data.get(f"edu{n}_grad_year", "").strip()
        gpa = data.get(f"edu{n}_gpa", "").strip()
        gpa_str = f" | GPA: {gpa}" if gpa else ""
        out.append(f"{degree} in {field} | {school} | {year}{gpa_str}")
    out.append("")

    out.append("SKILLS")
    if data.get("technical_skills", "").strip():
        out.append(f"Technical: {data['technical_skills'].strip()}")
    if data.get("tools", "").strip():
        out.append(f"Tools: {data['tools'].strip()}")
    if data.get("soft_skills", "").strip():
        out.append(f"Soft Skills: {data['soft_skills'].strip()}")
    out.append("")

    has_projects = False
    for n in (1, 2):
        name = data.get(f"proj{n}_name", "").strip()
        desc = data.get(f"proj{n}_description", "").strip()
        if not name or not desc:
            continue
        if not has_projects:
            out.append("PROJECTS")
            out.append("")
            has_projects = True
        url = data.get(f"proj{n}_url", "").strip()
        out.append(f"{name} | {url}" if url else name)
        out.append(_format_bullets(desc) if "\n" in desc else f"• {desc}")
        out.append("")

    certs = data.get("certifications", "").strip()
    if certs:
        out.append("CERTIFICATIONS")
        for cert in certs.splitlines():
            cert = cert.strip().lstrip("•-– ")
            if cert:
                out.append(f"• {cert}")
        out.append("")

    return "\n".join(out).rstrip()
