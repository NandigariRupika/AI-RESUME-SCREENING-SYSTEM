def extract_skills(text):

    skills_list = [
        "Python",
        "Java",
        "SQL",
        "Django",
        "React",
        "JavaScript",
        "HTML",
        "CSS",
        "Machine Learning",
        "Deep Learning",
        "MySQL",
        "Git",
        "Docker",
        "AWS"
    ]

    found_skills = []

    text = text.lower()

    for skill in skills_list:
        if skill.lower() in text:
            found_skills.append(skill)

    return ", ".join(found_skills)