import os, http.server, socketserver, webbrowser, threading

ROOT = r"E:\ZhuoMian\奥贝维勒\人工检查\frontend"
PORT = 8899

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)
    def log_message(self, f, *args):
        pass

def start():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("Serving at http://127.0.0.1:" + str(PORT))
        print("Open http://127.0.0.1:" + str(PORT) + "/index.html")
        httpd.serve_forever()

threading.Thread(target=start, daemon=True).start()
webbrowser.open("http://127.0.0.1:" + str(PORT) + "/index.html")
input("Press Enter to stop...")