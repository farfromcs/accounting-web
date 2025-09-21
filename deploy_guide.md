# Accounting-Web 部署指南

## 方法1：Railway 部署（推荐）

### 步骤：
1. 访问 [Railway.app](https://railway.app)
2. 使用GitHub账号登录
3. 点击 "New Project" -> "Deploy from GitHub repo"
4. 选择您的项目仓库
5. 等待自动部署完成
6. 获得公网URL，如：`https://your-app.railway.app`

### 优点：
- ✅ 免费额度充足
- ✅ 自动部署
- ✅ 支持自定义域名
- ✅ 自动HTTPS

## 方法2：Heroku 部署

### 步骤：
1. 安装 Heroku CLI
2. 登录：`heroku login`
3. 创建应用：`heroku create your-app-name`
4. 部署：`git push heroku main`
5. 访问：`https://your-app-name.herokuapp.com`

## 方法3：使用 ngrok（快速测试）

### 步骤：
1. 下载 ngrok：https://ngrok.com/download
2. 注册账号获取 authtoken
3. 配置：`ngrok authtoken YOUR_TOKEN`
4. 启动应用：`python start_public.py`
5. 新终端运行：`ngrok http 5000`
6. 复制公网URL分享

## 方法4：VPS部署

### 使用 Docker：
```bash
# 构建镜像
docker build -t accounting-web .

# 运行容器
docker run -p 80:5000 accounting-web
```

### 直接部署：
```bash
# 安装依赖
pip install -r requirements.txt

# 使用 Gunicorn 运行
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

## 安全注意事项

⚠️ **重要**：部署到公网前请：
1. 修改默认SECRET_KEY
2. 使用生产数据库（PostgreSQL）
3. 启用HTTPS
4. 设置防火墙规则
5. 定期备份数据

## 环境变量配置

创建 `.env` 文件：
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://user:pass@host:port/db
FLASK_ENV=production
```
