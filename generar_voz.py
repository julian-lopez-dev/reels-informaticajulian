"""Lee guiones/*.json {"voz","estilo","frases":[...]} y crea voz/<nombre>.wav. La clave solo viaja en la cabecera."""
import base64, json, os, pathlib, time, urllib.error, urllib.request
API = os.environ.get("API_BASE", "https://generativelanguage.googleapis.com/v1beta")
KEY = os.environ["GEMINI_API_KEY"].strip().strip("\"'").strip()
if "=" in KEY[:20]: KEY = KEY.split("=", 1)[1].strip().strip("\"'")

def pedir(ruta, cuerpo=None):
    r = urllib.request.Request(API + ruta, data=json.dumps(cuerpo).encode() if cuerpo else None,
                               headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
    for n in range(4):
        try:
            return json.load(urllib.request.urlopen(r, timeout=180))
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:500]
            if e.code not in (429, 500, 503) or n == 3:
                raise SystemExit(f"Error {e.code}: {msg}")
            time.sleep(25 * (n + 1))

def audio(o):
    if isinstance(o, dict):
        if isinstance(o.get("data"), str) and len(o["data"]) > 1000: return o["data"]
        o = list(o.values())
    if isinstance(o, list):
        for x in o:
            a = audio(x)
            if a: return a

def main():
    voz = pathlib.Path("voz"); voz.mkdir(exist_ok=True)
    for g in sorted(pathlib.Path("guiones").glob("*.json")):
        d = json.loads(g.read_text("utf-8")); sal, err = voz / f"{g.stem}.wav", voz / f"{g.stem}.error.txt"
        if sal.exists(): continue
        try:
            if d.get("diagnostico"):
                res = {"formato": "AIza" if KEY.startswith("AIza") else "AQ" if KEY.startswith("AQ.") else "otro", "longitud_normal": 35 <= len(KEY) <= 120, "tiene_espacios": any(c.isspace() for c in KEY)}
                cuerpo = lambda v: {"model": "gemini-3.8-flash-tts", "input": [{"type": "user_input", "content": [{"type": "text", "text": "Hola, esto es una prueba."}]}], "response_format": {"type": "audio", "mime_type": "audio/wav", "sample_rate": 24000}, "generation_config": {"speech_config": [{"voice": v}]}}
                for n, ruta, c in [("modelos", "/models?pageSize=5", None), ("voces", "/voices?pageSize=5", None), ("voz_Hali", "/interactions", cuerpo("Hali")), ("voz_Kore", "/interactions", cuerpo("Kore"))]:
                    try: r = pedir(ruta, c); res[n] = "ok" if c is None or audio(r) else "sin audio: " + json.dumps(r)[:300]
                    except SystemExit as e: res[n] = str(e).replace(KEY, "***")[:450]
                (voz / f"{g.stem}.txt").write_text(json.dumps(res, ensure_ascii=False, indent=1)); g.unlink(); continue
            if d.get("listar_voces"):
                (voz / "voces.json").write_text(json.dumps(pedir("/voices?pageSize=1000"), ensure_ascii=False)); continue
            r = pedir("/interactions", {"model": d.get("modelo", "gemini-3.8-flash-tts"),
                "input": [{"type": "user_input", "content": [{"type": "text", "text": "\n\n".join(d["frases"]),
                    "annotations": [{"type": "speech_metadata", "style": d["estilo"]}]}]}],
                "response_format": {"type": "audio", "mime_type": "audio/wav", "sample_rate": 24000},
                "generation_config": {"speech_config": [{"voice": d["voz"]}]}})
            a = audio(r)
            if not a: raise SystemExit("Respuesta sin audio")
            sal.write_bytes(base64.b64decode(a)); err.unlink(missing_ok=True)
        except SystemExit as e:
            err.write_text(str(e).replace(KEY, "***")); print(e)

if __name__ == "__main__": main()
