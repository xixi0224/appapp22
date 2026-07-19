#!/bin/bash
set -e

echo "=== ZhiNote 部署脚本 ==="
echo ""

echo "1. 安装后端依赖..."
pip install -r requirements.txt

echo ""
echo "2. 安装前端依赖..."
cd ../zhinote-web
if [ ! -d "node_modules" ]; then
  npm install
fi

echo ""
echo "3. 构建前端..."
npm run build

echo ""
echo "4. 返回后端目录..."
cd ../ZhiNote2.0hou

echo ""
echo "5. 启动后端服务..."
python start_backend.py
