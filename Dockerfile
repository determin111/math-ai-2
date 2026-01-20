FROM python:3.9-slim

WORKDIR /app

# 设置清华镜像源提速
RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple

# 分层安装以应对热点断网问题
RUN pip install --no-cache-dir flask
RUN pip install --no-cache-dir numpy --default-timeout=1000

# 复制项目文件
COPY . .

EXPOSE 5000

# 启动程序
CMD ["python", "app.py"]