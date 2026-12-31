"""All portfolio content lives here. Edit this file to change the website text."""

PROFILE = {
    "name": "Shivani Pal",
    "title": "Aspiring Data Analyst & Data Scientist",
    "location": "Bhopal, India",
    "email": "shivanipal7415@gmail.com",
    "phone": "+91-7415100952",
    "github": "https://github.com/shivani-pal7",
    "linkedin": "https://www.linkedin.com/in/shivani-pal-b91ab340a",
    "portfolio_repo": "https://github.com/shivani-pal7/data-analytics-portfolio",
    "tagline": "I turn messy data into clear answers using Excel, SQL, Python and Power BI.",
    "intro": (
        "I recently completed a 5-month Data Science course at Cybrom Technology, Bhopal. "
        "I enjoy cleaning data, finding what the numbers are saying, and explaining it in a simple way."
    ),
}

ABOUT = [
    "I’m Shivani, a fresher from Bhopal who is starting a career in data. I recently completed a "
    "5-month Data Science course at Cybrom Technology, where I also worked as a Data Science intern.",
    "My background is a bit different: I have a Master’s in Political Science and a BA in Political "
    "Science, Economics and History. That training taught me to read evidence carefully and to explain "
    "a finding clearly, and I use the same habits when I work with data.",
    "Most of my projects start with messy data, so I clean and check it before I analyze anything. "
    "I use Excel, SQL, Python and Power BI, and I like projects where I can go from raw data to "
    "a dashboard or a working app.",
    "Before moving into data, I worked for one year as a tele caller at Ever Staffing Services. "
    "I handled inbound and outbound calls and worked to a target of 100 calls a day, so I’m "
    "comfortable talking to people and explaining things clearly.",
]

STATS = [
    {"value": "5", "label": "Month Data Science course"},
    {"value": "5+", "label": "Data projects"},
    {"value": "4", "label": "Certifications"},
    {"value": "1 yr", "label": "Work experience"},
]

SKILLS = [
    {"group": "Excel", "icon": "▦",
     "items": ["Formulas", "Sorting & Filtering", "Pivot Tables", "Dashboards", "Slicers"]},
    {"group": "SQL", "icon": "⛁",
     "items": ["MySQL", "SELECT / WHERE", "JOINs", "GROUP BY", "Subqueries", "Window functions"]},
    {"group": "Python", "icon": "⌘",
     "items": ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Jupyter Notebook"]},
    {"group": "Data Analysis", "icon": "∑",
     "items": ["Data cleaning", "Missing values", "EDA", "Descriptive statistics",
               "Correlation", "Hypothesis testing"]},
    {"group": "Visualization", "icon": "◔",
     "items": ["Power BI", "DAX", "KPI cards", "Dashboards", "Charts & reports"]},
    {"group": "Machine Learning", "icon": "✦",
     "items": ["Regression", "Logistic Regression", "Feature scaling",
               "Feature engineering", "Train-test split"]},
]

SOFT_SKILLS = ["Adaptability", "Critical thinking", "Attention to detail",
               "Clear communication", "Quick learner"]

PROJECTS = [
        {
        "title": "AI Video Assistant",
        "summary": "An AI-powered web app that understands a video and helps users get answers, summaries and key information from it.",
        "points": [
            "Extracts information from a video and creates a clear summary",
            "Answers user questions about the video using AI",
            "Built with Python and Streamlit, deployed live on Streamlit Community Cloud",
        ],
        "tools": ["Python", "Streamlit", "AI/LLM API"],
        "link": "https://ai-video-assistant-n9lcwljgzckfqcvb8yqqn8.streamlit.app/",
        "link_label": "Try the App",
        "image": "img/AI Video Assistant.png",
        "github": "https://github.com/shivani-pal7/AI-Video-Assistant"
    },
    {
        "title": "CardioCheck: Heart Disease Risk Prediction",
        "tools": ["Python", "Logistic Regression", "Flask", "Web App"],
        "summary": "A web app that predicts heart-disease risk from health details.",
        "points": [
            "Cleaned the dataset first and fixed cholesterol values that were wrongly recorded as zero.",
            "Trained a Logistic Regression model on 918 patient records with 11 health parameters.",
            "Deployed it as a live app with a cloud database and support for 10 Indian languages.",
        ],
        "link": "https://cardiocheck-19o0.onrender.com",
        "link_label": "Open live app",
        "github":"https://github.com/shivani-pal7/cardiocheck",
        "image": "img/Cardiocheck.png"
    },
    {
            "title": "StudentMind: Student Mental Health Check",
            "tools": ["Python", "Flask", "scikit-learn", "Gemini API", "PostgreSQL", "JavaScript"],
            "summary": "ML, NLP aur Gemini AI se student ka mental wellness score, tips aur personalised plan batane wala web app.",
            "points": [
                "Random Forest model (test R² 0.88) se wellness score ki prediction",
                "NLP se student ke likhe text ka sentiment aur topics ka analysis",
                "Gemini AI se personalised plan aur chat assistant",
                "Signup/login, email OTP password reset, history aur admin dashboard, 3 bhashaon mein"
            ],
            "link": 'https://stduent-mental-health.onrender.com',
            "link_label": "View Website",
            "github": "https://github.com/shivani-pal7/stduent_mental_health",
            "image": "img/studentmind.png"
    },
    {
        "title": "Vrinda Store Sales Analysis",
        "tools": ["Microsoft Excel", "Pivot Tables", "Dashboard"],
        "summary": "An Excel dashboard on 31,047 orders worth ₹2.12 crore across 7 sales channels.",
        "points": [
            "Built pivot tables and a dashboard with slicers for channel, gender and order status.",
            "Women made 64% of sales and Amazon had 35.5% of orders.",
            "Maharashtra was the top state with ₹29.9 lakh in sales.",
        ],
        "link": "https://github.com/shivani-pal7/data-analytics-portfolio",
        "link_label": "View on GitHub",
    },
    {
        "title": "Superstore Sales & Profit Dashboard",
        "tools": ["Power BI", "DAX"],
        "summary": "A dashboard on 9,994 retail transactions from 2014 to 2017.",
        "points": [
            "Added KPI cards, slicers, and sales and profit views by category, region, segment and month.",
            "Wrote DAX measures for sales, profit, orders and customers.",
            "Sales were $2.30M at a 12.5% margin. Furniture made only 2.5% and the Central region was lowest at 7.9%.",
        ],
        "link": "https://github.com/shivani-pal7/data-analytics-portfolio",
        "link_label": "View on GitHub",
    },
    {
        "title": "Cyber Crime Data Analysis",
        "tools": ["Python", "Pandas", "NumPy", "Matplotlib", "Seaborn"],
        "summary": "Exploratory analysis of 10,000 cyber crime records from 10 countries.",
        "points": [
            "Cleaned the data and made 10+ charts by country, crime type and severity.",
            "Looked at India separately by state and city.",
            "India had the most cases (30.5%) and the highest losses (₹4.99 crore). Credit Card Fraud was the most common crime type.",
        ],
        "link": "https://github.com/shivani-pal7/data-analytics-portfolio",
        "link_label": "View on GitHub",
    },
    {
        "title": "Pizza Sales Analysis",
        "tools": ["SQL", "MySQL"],
        "summary": "14 SQL queries to study orders, revenue and pizza sales.",
        "points": [
            "Used joins, subqueries and window functions.",
            "Looked at revenue, order timing and the best-selling categories.",
        ],
        "link": "https://github.com/shivani-pal7/data-analytics-portfolio",
        "link_label": "View on GitHub",
    },
    
]

EXPERIENCE = [
    {
        "role": "Data Science Intern",
        "org": "Cybrom Technology, Bhopal",
        "period": "Internship",
        "points": [
            "Built CardioCheck, a web app that predicts heart-disease risk.",
            "Cleaned the data, analyzed it in Excel with correlation and pivot tables, and built a Logistic Regression model.",
            "Deployed the model as a live web app.",
        ],
    },
    {
        "role": "Tele Caller (Rider Hiring)",
        "org": "Ever Staffing Services",
        "period": "1 Year",
        "points": [
            "Handled both inbound and outbound calls for rider hiring, working to a target of 100 calls a day.",
            "Spoke with candidates, explained the job clearly and answered their questions.",
        ],
    },
]

EDUCATION = [
    {"title": "Data Science Course (5 Months)", "org": "Cybrom Technology, Bhopal",
     "period": "Completed Oct 2026"},
    {"title": "Master of Arts in Political Science", "org": "Rani Awantibai Lodhi University",
     "period": "2024 – 2026"},
    {"title": "Bachelor of Arts (Political Science, Economics, History)",
     "org": "Maharaja Chhatrasal Bundelkhand University", "period": "2021 – 2024"},
]

# Put each certificate image in static/certificates/ with the file name given in "image".
# If the image is missing, the card still shows without a picture.
CERTIFICATES = [
    {"title": "Data Science Course Completion", "org": "Cybrom Technology Pvt. Ltd.",
     "date": "30 Oct 2026", "detail": "5-month training | ID: MP752DS102026",
     "image": "data-science-cybrom.jpg"},
    {"title": "Python Libraries", "org": "Cybrom Technology Pvt. Ltd.",
     "date": "21 Aug 2026", "detail": "2-month training",
     "image": "python-libraries-cybrom.jpg"},
    {"title": "Introduction to Data Analytics", "org": "Simplilearn SkillUp",
     "date": "14 Jul 2026", "detail": "Credential ID: 10467250",
     "image": "data-analytics-simplilearn.jpg"},
    {"title": "Data Analytics Job Simulation", "org": "Quantium (via Forage)",
     "date": "Jul 2026", "detail": "Virtual experience program",
     "image": "quantium-forage.jpg"},
]
