# Resume Analyzer

A simple Python tool that reads a PDF resume, checks for important job skills, finds missing skills, and gives a match score.

# What This Project Does

• Reads PDF Resumes: Extracts text from any uploaded PDF resume using pypdf.
• Matches Skills: Checks which important skills (like HTML, CSS, JavaScript, SQL, Git, API) are present in the resume.
• Finds Missing Skills: Lists the skills that you should add to improve your resume.
• Suggests Removals: Points out unnecessary personal details (like father's name, marital status, religion, or declaration) that are not needed in modern resumes.
• Calculates Score: Gives a clear match percentage (%) based on the required skills.

# Tools & Libraries Used

• Language: Python
• Libraries: pypdf, streamlit

# Project Structure

Show Code
Download diagram SVG

# How to Run on Your Computer

1. Download the project:bash
git clone https://github.com/your-username/Resume-Analyzer.git
cd Resume-Analyzer
Use code with caution.
2. Install required libraries:bash
pip install -r requirements.txt
Use code with caution.
3. Run the code:
	• To run the Python script:bash
python resume_analyzer.py
Use code with caution.
	• To run the Streamlit web app:bash
streamlit run app.py
Use code with caution.
