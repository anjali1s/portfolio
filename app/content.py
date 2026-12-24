SKILLS = {
    "Programming": ["Python", "C++", "Java", "C"],
    "Frontend": ["HTML", "CSS", "JavaScript", "React"],
    "Backend": ["Django", "REST APIs"],
    "Databases": ["SQLite", "MySQL"],
    "Tools": ["Git", "GitHub", "Postman", "Render"],
    "Fundamentals": ["OOP", "DBMS", "Data Structures and Algorithms", "Operating Systems"],
}

# Paste repository and live URLs into "github" and "demo"; buttons appear automatically.
PROJECTS = [
    {"slug": "hercare", "title": "HerCare – Women’s Healthcare Assistant",
     "text": "An AI-powered women’s health awareness platform providing educational resources, cycle tracking, and conversational assistance.",
     "features": ["AI-powered health information assistant", "Retrieval-Augmented Generation (RAG)", "Period and ovulation tracking", "Mood and symptom monitoring", "Women’s health awareness resources"],
     "tech": ["Python", "LangChain", "Vector Database", "LLM API"], "github": "", "demo": ""},
    {"slug": "exam-system", "title": "Online Examination System",
     "text": "A role-based online examination platform designed to manage assessments with controlled access and examination timing.",
     "features": ["Admin, Teacher and Student roles", "User authentication", "Examination timer", "Late-entry restrictions", "Anti-cheating mechanisms", "Backend logic and frontend-backend integration"],
     "tech": ["Django", "SQLite", "HTML", "CSS", "JavaScript"], "note": "Second Position, SIC 2025 Hackathon (team of 5)", "github": "", "demo": ""},
    {"slug": "task-api", "title": "Task Manager API",
     "text": "A Django REST Framework application for creating and managing tasks through structured API endpoints.",
     "features": ["Task creation and management", "RESTful API endpoints", "Backend application logic", "API testing using Postman"],
     "tech": ["Python", "Django REST Framework", "SQLite", "Postman"], "github": "", "demo": ""},
]
