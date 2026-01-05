import ollama
from requests.exceptions import RequestException
from reader import extract_text_from_pdf
from readJobDescription import  get_job_description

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

    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}]
    )

    return response['message']['content']


if __name__ == '__main__':
    my_resume_text = extract_text_from_pdf("/Users/gforce/Documents/resume/VivekAshodhaResumedatalead.pdf")
    job_description = get_job_description("https://careers.siriusxm.com/careers/jobs/17159?lang=en-us")
    tailored_markdown = tailor_resume(my_resume_text, job_description)
    print(tailored_markdown)