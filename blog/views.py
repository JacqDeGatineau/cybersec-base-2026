from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from django.utils import timezone
from .forms import PostForm
from django.db import connection
#from django.contrib.auth.decorators import login_required
#from django.core.exceptions import PermissionDenied

import logging
logger = logging.getLogger('django.security')

def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})

#@login_required
def post_draft_list(request):
    posts = Post.objects.filter(published_date__isnull=True).order_by('created_date')
    return render(request, 'blog/post_draft_list.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    return render(request, 'blog/post_detail.html', {'post': post})

#@login_required
def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})

#@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        logger.warning('Unauthorized edit attempt on post %s by %s', pk, request.user)
        raise PermissionDenied
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_edit.html', {'form': form})

#@login_required
def post_publish(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        logger.warning('Unauthorized publish attempt on post %s by %s', pk, request.user)
        raise PermissionDenied
    if request.method=='POST':
        post.publish()
    return redirect('post_detail', pk=pk)

def post_search(request):
    query = request.GET.get('q', '')

    with connection.cursor() as cursor:
        #cursor.execute("SELECT id, title, text FROM blog_post WHERE title LIKE %s AND published_date IS NOT NULL", [f'%{query}%'])
        cursor.execute(f"SELECT id, title, text FROM blog_post WHERE title LIKE '%{query}%' AND published_date IS NOT NULL")

        posts = cursor.fetchall()
    return render(request, 'blog/search_results.html', {'posts': posts})
