from django.shortcuts import render
from resumes.models import Resume
from jobs.models import Job
from .matching import calculate_match_score


def match_resume(request):

    resumes = Resume.objects.all()
    jobs = Job.objects.all()

    results = []

    for resume in resumes:

        for job in jobs:

            result = calculate_match_score(
                resume.skills,
                job.required_skills
            )

            results.append({

                'resume': resume,

                'job': job,

                'score': result['score'],

                'matched_skills': result['matched_skills'],

                'missing_skills': result['missing_skills']

            })


    return render(
        request,
        'screening/match_result.html',
        {
            'results': results
        }
    )