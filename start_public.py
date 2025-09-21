#!/usr/bin/env python3
"""
启动公共访问版本的Accounting-Web
使用ngrok进行内网穿透
"""

import subprocess
import time
import webbrowser
from app import create_app

def start_app():
    """启动Flask应用"""
    app = create_app()
    
    # 在后台启动Flask应用
    print("🚀 启动Accounting-Web应用...")
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

if __name__ == "__main__":
    print("=" * 50)
    print("🌐 Accounting-Web 公共访问启动器")
    print("=" * 50)
    print()
    print("📋 使用说明：")
    print("1. 确保已安装ngrok: https://ngrok.com/download")
    print("2. 注册ngrok账号并获取authtoken")
    print("3. 运行: ngrok authtoken YOUR_TOKEN")
    print("4. 在另一个终端运行: ngrok http 5000")
    print("5. 复制ngrok提供的公网URL分享给其他人")
    print()
    print("⚠️  注意：这是开发版本，请勿用于生产环境")
    print("=" * 50)
    print()
    
    try:
        start_app()
    except KeyboardInterrupt:
        print("\n👋 应用已停止")
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        print("请检查端口5000是否被占用")
