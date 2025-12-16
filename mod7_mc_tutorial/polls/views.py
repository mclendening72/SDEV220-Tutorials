from django.shortcuts import get_object_or_404, render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Question, Choice
from .forms import VoteForm, CommentForm


def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    form = VoteForm()
    form.fields["choice"].choices = [
        (choice.id, choice.choice_text) for choice in question.choice_set.all()
    ]

    comment_form = CommentForm()
    comments = question.comment_set.order_by("-created_at")

    return render(
        request,
        "polls/detail.html",
        {
            "question": question,
            "form": form,
            "comment_form": comment_form,
            "comments": comments,
        },
    )


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    form = VoteForm(request.POST)
    form.fields["choice"].choices = [
        (choice.id, choice.choice_text) for choice in question.choice_set.all()
    ]

    if form.is_valid():
        selected_choice = get_object_or_404(
            Choice, pk=form.cleaned_data["choice"]
        )
        selected_choice.votes += 1
        selected_choice.save()
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))

    return render(request, "polls/detail.html", {"question": question, "form": form})


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})


def add_comment(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.question = question
            comment.save()

    return HttpResponseRedirect(reverse("polls:detail", args=(question.id,)))
