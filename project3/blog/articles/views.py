# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

# Правильный импорт - предполагая, что models.py находится в том же приложении
from .models import Article

def home(request):
    try:
        # Получаем все статьи с сортировкой по дате (сначала новые)
        posts_list = Article.objects.all().order_by('-created_date')

        # Добавляем пагинацию (например, по 10 статей на страницу)
        paginator = Paginator(posts_list, 10)
        page = request.GET.get('page')

        try:
            posts = paginator.page(page)
        except PageNotAnInteger:
            # Если страница не является целым числом, показываем первую страницу
            posts = paginator.page(1)
        except EmptyPage:
            # Если страница вне диапазона, показываем последнюю страницу
            posts = paginator.page(paginator.num_pages)

        return render(request, 'archive.html', {"posts": posts})

    except Exception as e:
        # В реальном проекте лучше использовать логирование
        # и конкретные исключения вместо общего Exception
        return HttpResponse(f"Произошла ошибка: {str(e)}")