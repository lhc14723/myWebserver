# 我的webserver

## 简介
- 本项目是用Python编写，在django框架下的一个web服务器
- 目前本项目能够正常的运行，接受浏览器的请求并且可以正确响应，将本地的html文件发送至浏览器
- 数据库还未搭建，在数据库处理完毕后将会写一个论坛以实现各种功能

## 如何使用
### 安装
1. 配置虚拟环境
```bash
#更新包列表
sudo apt update
#安装python3和pip
sudo apt install python3 python3-pip python3-venv -y
#验证安装
python3 --version
pip3 --version

# 创建项目文件夹（示例叫 myproject）

mkdir ~/myproject
cd ~/myproject
# 创建虚拟环境（venv 文件夹可自定义名）
python3 -m venv venv

# 激活（注意前面的 (venv) 标识）
source venv/bin/activate

# 现在 pip 安装的包都在这个环境里，不影响系统
pip install numpy pandas requests

# 查看已安装的包
pip list

#关闭虚拟环境
deactivate
```
2. 安装django框架
```bash
#使用pip安装django
pip install django
#验证安装
django-admin --version
```

3. 运行webserver
```bash
#终端输入以下指令即可运行
python manage.py runserver
```
