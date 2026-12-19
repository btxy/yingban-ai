"""启动脚本。

本地演示：python run.py
手机 APP 调试：设置环境变量 HOST=0.0.0.0，手机与电脑连同一 Wi-Fi，
              APP 设置页填写 http://<电脑局域网IP>:8000 即可连接。
"""
import os
import uvicorn

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("app.main:app", host=host, port=port, reload=False)
