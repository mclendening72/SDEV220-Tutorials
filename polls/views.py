context = {"latest_question_list": Question.objects.order_by("-pub_date")[:5],}

return render(request, "polls/index.html", context)
