# 天机变游戏 Docker 配置 - Web App Version
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 复制所有文件到工作目录
# The build context is the 'game_prototype' directory.
COPY . .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 暴露应用程序运行的端口
EXPOSE 9000

# 使用Gunicorn启动web应用
CMD ["gunicorn", "--bind", "0.0.0.0:9000", "--workers", "2", "app:app"]