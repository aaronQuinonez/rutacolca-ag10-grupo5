"""Intermediario stdio que registra cada mensaje JSON-RPC entre el host y el servidor.
Uso (como comando del servidor en el host): python espia.py rutacolca_mcp.py"""
import subprocess, sys, threading, json, pathlib, os

LOG = pathlib.Path(os.environ.get("RUTACOLCA_TRAZA_MCP") or pathlib.Path(__file__).with_name("trafico.jsonl"))
hijo = subprocess.Popen([sys.executable, sys.argv[1]], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def copiar(origen, destino, sentido):
    for linea in iter(origen.readline, b""):
        with LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"sentido": sentido, "mensaje": json.loads(linea)}, ensure_ascii=False) + "\n")
        destino.write(linea); destino.flush()


threading.Thread(target=copiar, args=(hijo.stdout, sys.stdout.buffer, "servidor→host"), daemon=True).start()
copiar(sys.stdin.buffer, hijo.stdin, "host→servidor")
hijo.stdin.close(); hijo.wait()
