from django.shortcuts import render
from datetime import datetime
# Create your views here.

def index(request):
    # 准备要传给模板的数据（字典格式）
    context = {
        'title': '我的 Django 网站',          
        'heading': '你好，Django！',           
        'description': '这是从 Python 分离出来的 HTML 模板',
        'current_time': datetime.now().strftime("%Y年%m月%d日 %H:%M:%S"),
        'user': '访客'  
    }
    return render(request, 'home/index.html', context)
    
def hello(request):
    return render(request,'home/hello.html')
