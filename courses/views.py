from django.shortcuts import render, redirect
from .models import Course, Lesson, Question, Choice, Submission

def course_detail(request, course_id):
    course = Course.objects.get(id=course_id)
    lessons = Lesson.objects.filter(course=course)
    return render(request, 'course_details_bootstrap.html', {
        'course': course,
        'lessons': lessons
    })


def submit(request):
    if request.method == "POST":
        for key, value in request.POST.items():
            if key.startswith("question_"):
                question_id = key.split("_")[1]
                choice_id = value
                Submission.objects.create(
                    question_id=question_id,
                    selected_choice_id=choice_id
                )
        return redirect('show_result')


def show_exam_result(request):
    submissions = Submission.objects.all()
    score = 0

    for sub in submissions:
        if sub.selected_choice.is_correct:
            score += 1

    return render(request, 'result.html', {'score': score})