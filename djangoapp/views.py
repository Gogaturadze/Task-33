from django.shortcuts import render, redirect

from .forms import AddPostForm, CommentForm
from .models import Post


# Create your views here.
def all_posts(request):
    posts = Post.objects.all()
    return render(request, 'all_post.html', {"posts": posts})


def add_post(request):
    if request.method == 'POST':
        form = AddPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_post')

    else:
        form = AddPostForm()
    return render(request, 'add_post.html', {'form': form})


def delete_post(request, post_id):
    if request.method == 'POST':
        Post.objects.get(id=post_id).delete()
    return redirect('all_post')


def detail_post(request, post_id):
    post = Post.objects.get(id=post_id)

    # Handle comment submission
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('detail_post', post_id=post.id)
    else:
        comment_form = CommentForm()

    comments = post.comments.all().order_by('-created_at')

    return render(request, 'detailed_post.html', {
        'detailed_post': post,
        'comment_form': comment_form,
        'comments': comments
    })



def edit_post(request, post_id):
    post = Post.objects.get(id=post_id)
    if request.method == 'POST':
        form = AddPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('detail_post', post_id=post.id)
    else:
        form = AddPostForm(instance=post)
    return render(request, 'edit_post.html', {'form': form, 'post': post})

