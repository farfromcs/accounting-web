# Railway 部署指南 - 永久免费在线

## 步骤1：准备代码
1. 确保所有文件都在 `accounting_web` 文件夹中
2. 检查 `requirements.txt` 包含所有依赖
3. 检查 `railway.json` 配置文件

## 步骤2：上传到GitHub
1. 访问 https://github.com
2. 点击 "New repository"
3. 仓库名：`accounting-web`
4. 选择 "Public"（免费用户只能创建公开仓库）
5. 点击 "Create repository"

## 步骤3：上传代码
```bash
# 在项目目录中运行
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/你的用户名/accounting-web.git
git push -u origin main
```

## 步骤4：部署到Railway
1. 访问 https://railway.app
2. 点击 "Login with GitHub"
3. 点击 "New Project"
4. 选择 "Deploy from GitHub repo"
5. 选择你的 `accounting-web` 仓库
6. 点击 "Deploy Now"

## 步骤5：配置环境变量
在Railway控制台中：
1. 点击你的项目
2. 点击 "Variables" 标签
3. 添加环境变量：
   - `SECRET_KEY`: 生成一个随机字符串
   - `FLASK_ENV`: `production`

## 步骤6：获取访问链接
部署完成后，Railway会提供一个URL，类似：
`https://accounting-web-production-xxxx.up.railway.app`

## 步骤7：分享给朋友
把这个URL发给任何人，他们就能访问你的应用了！

## 优势
- 🆓 完全免费
- 🌐 永久在线（24/7）
- 🔄 自动部署
- 🔒 自动HTTPS
- 📱 支持移动端访问
- 🚀 全球CDN加速
