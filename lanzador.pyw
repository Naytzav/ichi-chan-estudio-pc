# Ichi-chan Estudio para computadora (Windows). Código propio de Ichigo News.
# Sirve la app (carpeta «app») solo dentro de esta computadora (127.0.0.1) y la abre en una ventana propia de Chrome
# (o de Edge si no hay Chrome), con un perfil aparte que recuerda el permiso de la cámara y la calibración.
# Al cerrar la ventana, el servidor se apaga solo. Nada sale a internet salvo la descarga de las voces (la primera vez).
import ctypes, functools, http.server, os, pathlib, socket, subprocess, threading, time, webbrowser

BASE = pathlib.Path(__file__).resolve().parent
APP = BASE / 'app'
PERFIL = BASE / 'perfil_navegador'
NAVEGADORES = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe'),
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
]


class Servidor(http.server.SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    # Solo el último fotograma del avatar, en memoria y sin audio.
    ultimo = (0, b'')

    def do_POST(self):
        host = self.headers.get('Host')
        port = self.server.server_port
        if (self.path != '/obs-frame' or host not in (f'localhost:{port}', f'127.0.0.1:{port}')
                or self.headers.get('Origin') != 'http://' + host):
            return self.send_error(403)
        try:
            size = int(self.headers.get('Content-Length', ''))
        except ValueError:
            return self.send_error(400)
        if not 12 <= size <= 5000000 or self.headers.get('Content-Type') != 'image/webp':
            return self.send_error(400)
        data = self.rfile.read(size)
        if len(data) != size or data[:4] != b'RIFF' or data[8:12] != b'WEBP':
            return self.send_error(400)
        Servidor.ultimo = (time.monotonic(), data)
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        if self.path != '/obs-frame':
            return super().do_GET()
        stamp, data = Servidor.ultimo
        if time.monotonic() - stamp > 1.5 or not data:
            self.send_response(204)
        elif self.headers.get('If-None-Match') == f'"{stamp}"':
            self.send_response(304)
        else:
            self.send_response(200)
            self.send_header('Content-Type', 'image/webp')
            self.send_header('Content-Length', str(len(data)))
            self.send_header('ETag', f'"{stamp}"')
            self.send_header('Cross-Origin-Resource-Policy', 'same-origin')
            self.end_headers()
            self.wfile.write(data)
            return
        self.end_headers()

    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      '.wasm': 'application/wasm', '.js': 'text/javascript', '.mjs': 'text/javascript',
                      '.vrm': 'application/octet-stream', '.task': 'application/octet-stream'}

    def log_message(self, *args):
        pass

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()


def puerto_libre():
    # Siempre el mismo puerto si se puede: así el navegador recuerda la calibración y los ajustes
    for p in range(8770, 8800):
        s = socket.socket()
        try:
            s.bind(('127.0.0.1', p))
            return p
        except OSError:
            continue
        finally:
            s.close()
    raise SystemExit('No hay un puerto libre')


def tamano_ventana():
    try:
        alto_pantalla = ctypes.windll.user32.GetSystemMetrics(1)
    except Exception:
        alto_pantalla = 1080
    alto = max(600, min(1000, alto_pantalla - 90))
    return int(alto * 0.5625), alto  # vertical 9:16, como el video de TikTok


def main():
    puerto = puerto_libre()
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', puerto), functools.partial(Servidor, directory=str(APP)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://localhost:{puerto}/'
    navegador = next((n for n in NAVEGADORES if os.path.exists(n)), None)
    if not navegador:
        webbrowser.open(url)
        time.sleep(6 * 3600)  # sin navegador propio no se sabe cuándo se cierra: se sirve 6 horas
        return
    ancho, alto = tamano_ventana()
    inicio = time.time()
    proc = subprocess.Popen([navegador, f'--app={url}', f'--user-data-dir={PERFIL}', f'--window-size={ancho},{alto}',
                             '--no-first-run', '--no-default-browser-check', '--autoplay-policy=no-user-gesture-required'])
    proc.wait()
    if time.time() - inicio < 5:
        # El navegador ya estaba abierto con este perfil y entregó la ventana a ese proceso: se sigue sirviendo un rato
        time.sleep(6 * 3600)
    srv.shutdown()


if __name__ == '__main__':
    main()
