import requests
from django.shortcuts import render

def fetch_user_by_id(request):
    user_data = None
    error = None

    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        if user_id:
            url = f'https://jsonplaceholder.typicode.com/users/{user_id}'
            response = requests.get(url)
            if response.status_code == 200:
                user_data = response.json()
            else:
                error = 'User not found.'

    return render(request, 'fetch_user.html', {'user_data': user_data, 'error': error})
