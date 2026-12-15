from django.shortcuts import render, redirect, get_object_or_404
from .models import Creature, Friend

def all_friends(request):
    friends=Friend.objects.all()
    q=request.GET.get('q', '').strip()
    if request.method=='POST':
        friends=friends.filter(q)
    return render(request, 'all.html', {'friends' : friends})

def create(request):
    creature=Creature.objects.all()
    if request.method=='POST':
        Friend.objects.create(
            nickname = request.POST.get('nickname'),
            creature_id = request.POST.get('creature_id'),
            age = request.POST.get('age'),
            personality = request.POST.get('personality'),
            hobby=request.POST.get('hobby'),
            loves = request.POST.get('loves'),
            talent = request.POST.get('talent'),
            country = request.POST.get('country'),
            picture=request.FILES.get('picture')
        )
        return redirect('all_friends')
    return render(request, 'form.html', {'nickname': 'Add Friend', 'creature': creature})

    

def update(request, pk):
    friend=get_object_or_404(Friend, pk=pk)
    creature=Creature.objects.all()
    if request.method=='POST':
        friend.nickname = request.POST.get('nickname')
        friend.creature_id = request.POST.get('creature_id')
        friend.age = request.POST.get('age')
        friend.personality = request.POST.get('personality')
        friend.hobby=request.POST.get('hobby')
        friend.loves = request.POST.get('loves')
        friend.talent = request.POST.get('talent')
        friend.country = request.POST.get('country')
        if request.FILES.get('picture'):
            friend.picture = request.FILES.get('picture')
        friend.save()
        return redirect('all_friends')
    return render(request, 'form.html', {'nickname': 'New Name', 'creature': creature})

def delete(request, pk):
    friend=get_object_or_404(Friend, pk=pk)
    if request.method=='POST':
        friend.delete()
        return redirect('all_friends')
    return render(request, 'delete.html', {'friend': friend})