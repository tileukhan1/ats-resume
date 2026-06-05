from django import forms


def _text(placeholder, **kw):
    return forms.TextInput(attrs={"class": "form-control", "placeholder": placeholder, **kw})


def _email(placeholder):
    return forms.EmailInput(attrs={"class": "form-control", "placeholder": placeholder})


def _url(placeholder):
    return forms.URLInput(attrs={"class": "form-control", "placeholder": placeholder})


def _textarea(placeholder="", rows=3):
    return forms.Textarea(attrs={"class": "form-control", "rows": rows, "placeholder": placeholder})


class ResumeForm(forms.Form):
    # ── Personal Info ─────────────────────────────────────────────────────────
    full_name = forms.CharField(max_length=100, label="Full Name",
        widget=_text("Alex Johnson"))
    email = forms.EmailField(label="Email Address",
        widget=_email("alex@example.com"))
    phone = forms.CharField(max_length=25, label="Phone Number",
        widget=_text("+7 777 123 4567"))
    location = forms.CharField(max_length=100, label="City, Country",
        help_text="e.g. Almaty, Kazakhstan",
        widget=_text("Almaty, Kazakhstan"))
    linkedin_url = forms.URLField(required=False, label="LinkedIn URL",
        widget=_url("https://linkedin.com/in/..."))
    github_url = forms.URLField(required=False, label="GitHub URL",
        widget=_url("https://github.com/..."))
    portfolio_url = forms.URLField(required=False, label="Portfolio / Website",
        widget=_url("https://yoursite.com"))
    target_job_title = forms.CharField(max_length=100, label="Target Job Title",
        help_text="e.g. Junior Django Developer — used to match keywords",
        widget=_text("Junior Django Developer"))

    # ── Experience 1 (required) ───────────────────────────────────────────────
    exp1_title = forms.CharField(max_length=100, label="Job Title",
        widget=_text("Backend Developer"))
    exp1_company = forms.CharField(max_length=100, label="Company Name",
        widget=_text("Tech Company Ltd."))
    exp1_location = forms.CharField(max_length=100, required=False, label="Location",
        widget=_text("Almaty, KZ"))
    exp1_start = forms.CharField(max_length=20, label="Start Date",
        help_text="e.g. Jan 2022", widget=_text("Jan 2022"))
    exp1_end = forms.CharField(max_length=20, label="End Date",
        help_text="e.g. Mar 2024 or Present", widget=_text("Present"))
    exp1_bullets = forms.CharField(label="Responsibilities & Achievements",
        help_text="One item per line. ATS rules applied automatically.",
        widget=_textarea("Built REST API with Django\nReduced page load time by 30%\nWorked in agile team of 5", rows=4))

    # ── Experience 2 (optional) ───────────────────────────────────────────────
    exp2_title = forms.CharField(max_length=100, required=False, label="Job Title",
        widget=_text("Junior Developer"))
    exp2_company = forms.CharField(max_length=100, required=False, label="Company Name",
        widget=_text("Another Company"))
    exp2_location = forms.CharField(max_length=100, required=False, label="Location",
        widget=_text(""))
    exp2_start = forms.CharField(max_length=20, required=False, label="Start Date",
        widget=_text("Jun 2020"))
    exp2_end = forms.CharField(max_length=20, required=False, label="End Date",
        widget=_text("Dec 2021"))
    exp2_bullets = forms.CharField(required=False, label="Responsibilities & Achievements",
        widget=_textarea("One item per line", rows=4))

    # ── Experience 3 (optional) ───────────────────────────────────────────────
    exp3_title = forms.CharField(max_length=100, required=False, label="Job Title",
        widget=_text(""))
    exp3_company = forms.CharField(max_length=100, required=False, label="Company Name",
        widget=_text(""))
    exp3_location = forms.CharField(max_length=100, required=False, label="Location",
        widget=_text(""))
    exp3_start = forms.CharField(max_length=20, required=False, label="Start Date",
        widget=_text(""))
    exp3_end = forms.CharField(max_length=20, required=False, label="End Date",
        widget=_text(""))
    exp3_bullets = forms.CharField(required=False, label="Responsibilities & Achievements",
        widget=_textarea("", rows=4))

    # ── Education 1 (required) ────────────────────────────────────────────────
    edu1_school = forms.CharField(max_length=150, label="University / School",
        widget=_text("Kazakh National University"))
    edu1_degree = forms.CharField(max_length=80, label="Degree",
        help_text="e.g. Bachelor of Science",
        widget=_text("Bachelor of Science"))
    edu1_field = forms.CharField(max_length=100, label="Field of Study",
        widget=_text("Computer Science"))
    edu1_grad_year = forms.CharField(max_length=10, label="Graduation Year",
        widget=_text("2023"))
    edu1_gpa = forms.CharField(max_length=15, required=False, label="GPA (optional)",
        widget=_text("3.8/4.0"))

    # ── Education 2 (optional) ────────────────────────────────────────────────
    edu2_school = forms.CharField(max_length=150, required=False, label="University / School",
        widget=_text(""))
    edu2_degree = forms.CharField(max_length=80, required=False, label="Degree",
        widget=_text(""))
    edu2_field = forms.CharField(max_length=100, required=False, label="Field of Study",
        widget=_text(""))
    edu2_grad_year = forms.CharField(max_length=10, required=False, label="Graduation Year",
        widget=_text(""))

    # ── Skills ────────────────────────────────────────────────────────────────
    technical_skills = forms.CharField(label="Technical Skills",
        help_text="Comma-separated: Python, Django, REST API, PostgreSQL",
        widget=_textarea("Python, Django, REST API, PostgreSQL, HTML, CSS", rows=2))
    tools = forms.CharField(required=False, label="Tools & Technologies",
        help_text="Comma-separated: Git, Docker, Linux, VS Code",
        widget=_textarea("Git, Docker, Linux, VS Code", rows=2))
    soft_skills = forms.CharField(required=False, label="Soft Skills",
        widget=_textarea("Problem-Solving, Teamwork, Agile, Communication", rows=2))

    # ── Projects (optional) ───────────────────────────────────────────────────
    proj1_name = forms.CharField(max_length=100, required=False, label="Project 1 Name",
        widget=_text("E-Commerce API"))
    proj1_description = forms.CharField(required=False, label="Description",
        widget=_textarea("Built with Django REST Framework, PostgreSQL, JWT auth.", rows=3))
    proj1_url = forms.URLField(required=False, label="GitHub / Live URL",
        widget=_url("https://github.com/..."))

    proj2_name = forms.CharField(max_length=100, required=False, label="Project 2 Name",
        widget=_text(""))
    proj2_description = forms.CharField(required=False, label="Description",
        widget=_textarea("", rows=3))
    proj2_url = forms.URLField(required=False, label="GitHub / Live URL",
        widget=_url(""))

    # ── Certifications (optional) ─────────────────────────────────────────────
    certifications = forms.CharField(required=False, label="Certifications",
        help_text="One per line: e.g. AWS Certified Developer — 2024",
        widget=_textarea("AWS Certified Cloud Practitioner — 2024", rows=3))
