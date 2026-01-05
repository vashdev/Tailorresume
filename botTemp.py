# from openai import OpenAI
import google.generativeai as genai
import os
from requests.exceptions import RequestException
from reader import extract_text_from_pdf
from readJobDescription import  get_job_description
from dotenv import load_dotenv
load_dotenv()

# client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))
model = genai.GenerativeModel('gemini-1.5-flash')

def tailor_resume(resume_text, job_description):
    prompt = f"""
You are an expert Resume Writer and ATS Optimization Specialist.
JOB DESCRIPTION:
{job_description}
MY MASTER RESUME:
{resume_text}
TASK:
Rewrite my resume to perfectly match the Job Description.
RULES:
1. Use the EXACT keywords from the JD in skills and summary sections.
2. Rephrase bullet points to match the responsibilities and metrics they care about.
3. Do NOT lie or invent new experience.
4. Only use real experience from my resume.
5. Output in clean, well-formatted MARKDOWN.
"""

#    response = client.chat.completions.create(
#        model='gpt-4o-mini',
#        messages=[{'role': 'user', 'content': prompt}]
#    )
#    return response.choices[0].message.content

    response = model.generate_content(prompt)
    return response.text

if __name__ == '__main__':
    my_resume_text = extract_text_from_pdf("/Users/gforce/Documents/resume/DMI-ResumeArvindRamankole.pdf")
    job_description = get_job_description("https://careers.siriusxm.com/careers/jobs/17159?lang=en-us")
    tailored_markdown = tailor_resume(my_resume_text, job_description)
    print(tailored_markdown)