from django.shortcuts import render, redirect
from .models import Resume
from .forms import ResumeForm
from .ai_utils import extract_text_from_pdf
from .skill_extractor import extract_skills


def resume_list(request):

    resumes = Resume.objects.all()

    return render(
        request,
        'resumes/resume_list.html',
        {
            'resumes': resumes
        }
    )


def upload_resume(request):

    if request.method == 'POST':

        form = ResumeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            # Save uploaded resume
            resume = form.save()

            # Extract text from PDF
            text = extract_text_from_pdf(
                resume.resume_file
            )

            # Store extracted resume text
            resume.resume_text = text

            # Extract skills automatically
            skills = extract_skills(text)

            # Store extracted skills
            resume.extracted_skills = skills

            # Save updated resume data
            resume.save()

            return redirect('resume_list')

    else:

        form = ResumeForm()


    return render(
        request,
        'resumes/upload_resume.html',
        {
            'form': form
        }
    )