from pypdf import PdfReader

# company data
COMPANY_DATA = {
    "company_name":[ ],
    "important_skills": ["html", "css", "javascript", "git", "api", "sql"],
    "optional_skills": ["react", "node", "angular", "vue", "flutter", "react native", "android", "kotlin", "php", "laravel", "asp.net", "java", "salesforce", "ui", "ux", "shopify"],
    "remove_items": ["father name", "marital status", "hobbies", "declaration", "religion"]}

# Resume analyzer main funcation
def analyze_resume(pdf_file):
  # Extract text from pdf
  reader = PdfReader(pdf_file)
  resume_text = ""
  for page in reader.pages:
    text = page.extract_text()
    if text:
      resume_text = resume_text + text + " "

  # Convert text to lowercase
  resume_lower = resume_text.lower()

  matched_skills = []  
  missing_skills = []  # skills to add
  items_to_remove = []  # skills to remove

  # Check required skills
  for skill in COMPANY_DATA["important_skills"]:
    if skill in resume_lower:
      matched_skills.append(skill)
    else:
      missing_skills.append(skill)

  # Check unnecessary items
  for item in COMPANY_DATA["remove_items"]:
    if item in resume_lower:
      items_to_remove.append(item)

  # Calculate percentage
  total_skills = len(COMPANY_DATA["important_skills"])
  matched_count = len(matched_skills)
  match_percentage = int((matched_count / total_skills) * 100)

  # Printing result
  print(f"""
    Company: {COMPANY_DATA['company_name']}
    Score: {match_percentage}%
    Matched: {matched_skills}
    Add: {missing_skills}
    Remove: {items_to_remove}
    """)

# Path of Pdf
analyze_resume(r"c:\Users\deves\Downloads\Resume_Template.pdf")
