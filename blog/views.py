from django.shortcuts import render, get_object_or_404
from .models import Topic, Comment

def blog_list(request):
    query = request.GET.get('q')
    if query:
        topics = Topic.objects.filter(TopicName__icontains=query)
    else:
        topics = Topic.objects.all()
    return render(request, 'blog/blog_list.html', {'topics': topics})

def topic_detail(request, topic_id):
    topic = get_object_or_404(Topic, pk=topic_id)
    comments = Comment.objects.filter(TopicID=topic_id)
    return render(request, 'blog/topic_detail.html', {'topic': topic, 'comments': comments})

def topic_search(request):
    query = request.GET.get('q')
    if query:
        topics = Topic.objects.filter(TopicName__icontains=query)
    else:
        topics = Topic.objects.all()
    return render(request, 'blog/topic_search.html', {'topics': topics, 'query': query})
