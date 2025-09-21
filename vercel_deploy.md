# Vercel 部署指南 - 免费永久在线

## 步骤1：安装Vercel CLI
```bash
npm install -g vercel
```

## 步骤2：登录Vercel
```bash
vercel login
```

## 步骤3：部署项目
```bash
# 在项目目录中运行
vercel
```

## 步骤4：配置环境变量
在Vercel控制台中：
1. 访问 https://vercel.com/dashboard
2. 选择你的项目
3. 点击 "Settings" -> "Environment Variables"
4. 添加：
   - `SECRET_KEY`: 随机字符串
   - `FLASK_ENV`: `production`

## 步骤5：获取访问链接
部署完成后会得到URL，类似：
`https://accounting-web-xxxx.vercel.app`

## 优势
- 🆓 完全免费
- ⚡ 极速部署
- 🌍 全球CDN
- 🔄 自动部署
- 📱 移动端优化
