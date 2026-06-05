from django import forms


class ResumeForm(forms.Form):
    # ── Personal Info ─────────────────────────────────────────────────────────
    full_name = forms.CharField(max_length=100, label="Full Name")
    email = forms.EmailField(label="Email Address")
    phone = forms.CharField(max_length=25, label="Phone Number")
    location = forms.CharField(max_length=100, label="City, Country", help_text="e.g. Almaty, Kazakhstan")
    linkedin_url = forms.URLField(required=False, label="LinkedIn URL")
    github_url = forms.URLField(required=False, label="GitHub URL")
    portfolio_url = forms.URLField(required=False, label="Portfolio / Website URL")
    target_job_title = forms.CharField(
        max_length=100,
        label="Target Job Title",
        help_text="e.g. Junior Django Developer — used by AI to match keywords",
    )

    # ── Experience 1 (required) ───────────────────────────────────────────────
    exp1_title = forms.CharField(max_length=100, label="Job Title")
    exp1_company = forms.CharField(max_length=100, label="Company Name")
    exp1_location = forms.CharField(max_length=100, required=False, label="Location")
    exp1_start = forms.CharField(max_length=20, label="Start Date", help_text="e.g. Jan 2022")
    exp1_end = forms.CharField(max_length=20, label="End Date", help_text="e.g. Mar 2024 or Present")
    exp1_bullets = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 4}),
        label="Responsibilities & Achievements",
        help_text="One item per line. AI will add action verbs and metrics.",
    )

    # ── Experience 2 (optional) ───────────────────────────────────────────────
    exp2_title = forms.CharField(max_length=100, required=False, label="Job Title")
    exp2_company = forms.CharField(max_length=100, required=False, label="Company Name")
    exp2_location = forms.CharField(max_length=100, required=False, label="Location")
    exp2_start = forms.CharField(max_length=20, required=False, label="Start Date")
    exp2_end = forms.CharField(max_length=20, required=False, label="End Date")
    exp2_bullets = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 4}),
        required=False,
        label="Responsibilities & Achievements",
    )

    # ── Experience 3 (optional) ───────────────────────────────────────────────
    exp3_title = forms.CharField(max_length=100, required=False, label="Job Title")
    exp3_company = forms.CharField(max_length=100, required=False, label="Company Name")
    exp3_location = forms.CharField(max_length=100, required=False, label="Location")
    exp3_start = forms.CharField(max_length=20, required=False, label="Start Date")
    exp3_end = forms.CharField(max_length=20, required=False, label="End Date")
    exp3_bullets = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 4}),
        required=False,
        label="Responsibilities & Achievements",
    )

    # ── Education 1 (required) ────────────────────────────────────────────────
    edu1_school = forms.CharField(max_length=150, label="University / School")
    edu1_degree = forms.CharField(max_length=80, label="Degree", help_text="e.g. Bachelor of Science")
    edu1_field = forms.CharField(max_length=100, label="Field of Study", help_text="e.g. Computer Science")
    edu1_grad_year = forms.CharField(max_length=10, label="Graduation Year", help_text="e.g. 2023")
    edu1_gpa = forms.CharField(max_length=15, required=False, label="GPA (optional)", help_text="e.g. 3.8/4.0")

    # ── Education 2 (optional) ────────────────────────────────────────────────
    edu2_school = forms.CharField(max_length=150, required=False, label="University / School")
    edu2_degree = forms.CharField(max_length=80, required=False, label="Degree")
    edu2_field = forms.CharField(max_length=100, required=False, label="Field of Study")
    edu2_grad_year = forms.CharField(max_length=10, required=False, label="Graduation Year")

    # ── Skills ────────────────────────────────────────────────────────────────
    technical_skills = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 2}),
        label="Technical Skills",
        help_text="Comma-separated: Python, Django, REST API, PostgreSQL, HTML, CSS",
    )
    tools = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 2}),
        required=False,
        label="Tools & Technologies",
        help_text="Comma-separated: Git, Docker, AWS, Linux, VS Code",
    )
    soft_skills = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 2}),
        required=False,
        label="Soft Skills",
        help_text="Comma-separated: Team Leadership, Agile, Problem-Solving",
    )

    # ── Projects (optional) ───────────────────────────────────────────────────
    proj1_name = forms.CharField(max_length=100, required=False, label="Project Name")
    proj1_description = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 3}),
        required=False,
        label="What it does & technologies used",
    )
    proj1_url = forms.URLField(required=False, label="GitHub / Live URL")

    proj2_name = forms.CharField(max_length=100, required=False, label="Project Name")
    proj2_description = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 3}),
        required=False,
        label="What it does & technologies used",
    )
    proj2_url = forms.URLField(required=False, label="GitHub / Live URL")

    # ── Certifications (optional) ─────────────────────────────────────────────
    certifications = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 3}),
        required=False,
        label="Certifications",
        help_text="One per line: e.g. AWS Certified Developer — 2024",
    )
