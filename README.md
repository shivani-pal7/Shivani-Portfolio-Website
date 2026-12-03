# Shivani Pal – Portfolio (Flask)

## Run on your computer
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Change the content
All text (about, skills, projects, experience, certificates) is in `data.py`. Edit it and refresh.

## Add certificate images
Save each image in `static/certificates/` with the file names listed in `data.py`:
- data-science-cybrom.jpg
- python-libraries-cybrom.jpg
- data-analytics-simplilearn.jpg
- quantium-forage.jpg

## Deploy free on Render
1. Upload this whole folder to a new GitHub repository.
2. On render.com: New > Web Service > connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Deploy. Render gives you a public link to put on LinkedIn and your resume.
