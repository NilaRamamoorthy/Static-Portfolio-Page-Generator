from flask import Flask

app = Flask(__name__)

# Sample Data (you can expand later)
skills_data = {
    "nila": ["Python", "Flask", "HTML", "CSS"],
    "ram": ["Java", "Spring Boot", "SQL"]
}

projects_data = {
    "nila": [
        {"title": "E-commerce Website", "tech": "Flask, Bootstrap"},
        {"title": "Blog System", "tech": "Python, SQLite"}
    ],
    "ram": [
        {"title": "Banking App", "tech": "Java, MySQL"},
        {"title": "Chatbot", "tech": "Spring Boot, REST API"}
    ]
}


# -------- Routes -------- #

@app.route("/portfolio/<name>")
def portfolio(name):
    return f"""
    <h1>Portfolio of {name.title()}</h1>
    <p>Welcome to {name.title()}'s portfolio page.</p>
    <ul>
        <li><a href='/portfolio/{name}/skills'>View Skills</a></li>
        <li><a href='/portfolio/{name}/projects'>View Projects</a></li>
    </ul>
    """


@app.route("/portfolio/<name>/skills")
def skills(name):
    skills_list = skills_data.get(name.lower(), ["No skills found"])
    return f"""
    <h2>Skills of {name.title()}</h2>
    <ul>
        {''.join(f'<li>{skill}</li>' for skill in skills_list)}
    </ul>
    <p><a href='/portfolio/{name}'>Back to Portfolio</a></p>
    """


@app.route("/portfolio/<name>/projects")
def projects(name):
    projects_list = projects_data.get(name.lower(), [])
    if not projects_list:
        return f"<h2>No projects found for {name.title()}</h2>"

    # Create HTML Table
    rows = "".join(
        f"<tr><td>{proj['title']}</td><td>{proj['tech']}</td></tr>"
        for proj in projects_list
    )

    return f"""
    <h2>Projects by {name.title()}</h2>
    <table border="1" cellpadding="5">
        <tr><th>Project Title</th><th>Technologies</th></tr>
        {rows}
    </table>
    <p><a href='/portfolio/{name}'>Back to Portfolio</a></p>
    """


if __name__ == "__main__":
    app.run(debug=False)
