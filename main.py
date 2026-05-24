from core.engine import run_agent
import config

def main():
    if not config.API_KEY:
        print("[!] 致命错误：未在 .env 中找到 DEEPSEEK_API_KEY。")
        return

    print("[*] 拓扑结构初始化完成。主控程序启动...")
    run_agent()

if __name__ == "__main__":
    main()