#!/bin/bash
# 帝国浮生记 快速启动脚本

cd "$(dirname "$0")"

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                            ║"
echo "║              帝 国 浮 生 记  -  启动器                      ║"
echo "║                                                            ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# 检查依赖
python3 -c "import blessed" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖..."
    pip3 install blessed
fi

echo "启动游戏..."
echo ""
python3 main.py
