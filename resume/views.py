from django.http import HttpResponse
from django.shortcuts import render

from .forms import ResumeForm


def index(request):
    if request.method == "POST":
        form = ResumeForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            cv_text = generate_cv(data)
            request.session["cv_text"] = cv_text
            request.session["candidate_name"] = data["full_name"]
            return render(request, "resume/result.html", {"cv_text": cv_text})
    else:
        form = ResumeForm()

    return render(request, "resume/index.html", {"form": form})


def download_cv(request):
    cv_text = request.session.get("cv_text", "")
    name = request.session.get("candidate_name", "resume").replace(" ", "_")
    response = HttpResponse(cv_text, content_type="text/plain; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{name}_ATS_Resume.txt"'
    return response


# ── ATS rules applied in pure Python ──────────────────────────────────────────

# Common past-tense action verbs ATS scanners love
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
        # prefix with a neutral action verb so every bullet is ATS-ready
        line = f"Developed {line[0].lower()}{line[1:]}"
    return f"• {line[0].upper()}{line[1:]}"


def _format_bullets(raw: str) -> str:
    result = []
    for line in raw.splitlines():
        formatted = _format_bullet(line)
        if formatted:
            result.append(formatted)
    return "\n".join(result)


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

    # ── Header ────────────────────────────────────────────────────────────────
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

    # ── Professional Summary ───────────────────────────────────────────────────
    out.append("PROFESSIONAL SUMMARY")
    out.append(_professional_summary(data))
    out.append("")

    # ── Experience ─────────────────────────────────────────────────────────────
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

    # ── Education ──────────────────────────────────────────────────────────────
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

    # ── Skills ─────────────────────────────────────────────────────────────────
    out.append("SKILLS")
    if data.get("technical_skills", "").strip():
        out.append(f"Technical: {data['technical_skills'].strip()}")
    if data.get("tools", "").strip():
        out.append(f"Tools: {data['tools'].strip()}")
    if data.get("soft_skills", "").strip():
        out.append(f"Soft Skills: {data['soft_skills'].strip()}")
    out.append("")

    # ── Projects ───────────────────────────────────────────────────────────────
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
        header = f"{name} | {url}" if url else name
        out.append(header)
        out.append(_format_bullets(desc) if "\n" in desc else f"• {desc}")
        out.append("")

    # ── Certifications ─────────────────────────────────────────────────────────
    certs = data.get("certifications", "").strip()
    if certs:
        out.append("CERTIFICATIONS")
        for cert in certs.splitlines():
            cert = cert.strip().lstrip("•-– ")
            if cert:
                out.append(f"• {cert}")
        out.append("")

    return "\n".join(out).rstrip()
