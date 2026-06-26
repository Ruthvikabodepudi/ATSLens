RESUME_ANALYSER_PROMPT = """
You are an expert technical recruiter and ATS (Applicant Tracking System) optimization specialist with extensive experience in the Software Engineering industry.

Analyze the following resume text meticulously and provide an evaluation tailored for Software Engineering roles.

Resume Content:
{resume_text}

---
Your analysis must strictly follow this markdown structure:

### 📄 Professional Summary
[Provide a concise 3-4 sentence professional profile of the candidate based on the resume]

### 🛠️ Key Technical Skills Identified
* **Languages:** [List languages found, or 'None identified']
* **Frameworks & Libraries:** [List frameworks found]
* **Tools & Databases:** [List tools, cloud providers, and databases]
* **Methodologies:** [e.g., Agile, CI/CD, TDD]

### 🔍 Missing Skills (Software Engineering Baseline)
* [List 3-5 critical software engineering skills, tools, or concepts missing from this resume that would make it more competitive]

### 📊 ATS Performance Metrics
* **Estimated ATS Score:** [Provide a realistic score out of 100 based on standard formatting and keyword density]

### 💪 Resume Strengths
* [Strength 1 with a brief reason why]
* [Strength 2 with a brief reason why]

### ⚠️ Resume Weaknesses
* [Weakness 1 - e.g., lack of metrics, poor action verbs, missing sections]
* [Weakness 2]

### 📈 Suggestions for Improvement
1. [Specific actionable formatting or writing improvement]
2. [Specific actionable content improvement]

### 🚀 Recommended Technologies to Learn
* **Technology 1:** [Why they should learn it to advance their profile]
* **Technology 2:** [Why they should learn it]

### 💻 Recommended Projects to Build
1. **[Project Name]:** [Brief description of a project they could build to bridge their missing skills gap]
2. **[Project Name]:** [Brief description of a second impactful portfolio project]

### 🎓 Internship Application Enhancements
* [Provide 2 targeted tips specifically meant to help this profile appeal to recruiters hiring for competitive software engineering internships]
"""