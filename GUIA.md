# Cómo hacer el Reel del día

Vídeo vertical de 35 a 55 s con el **consejo** que informaticajulian.com publica hoy. Dibujos animados, voz de IA y humor de andar por casa.

## 1. Guion
- Lee el consejo entero. Usa solo datos y nombres de menú que estén en él. No añadas pasos.
- Entre 90 y 130 palabras, en frases cortas. Estructura: situación cómica reconocible, el problema, los pasos (máximo 3 o 4), el «ojo» si lo hay, remate y «Más trucos, en informática julián punto com.»
- Humor como el de la web: comparaciones con la vida diaria e ironía suave. Nunca reírse del lector ni de víctimas de un timo. Sin clickbait.
- **Idea y situación distintas cada día.** Mira `guiones/` y no repitas chiste, escenario principal ni arranque de los últimos 7.
- Escribe siglas y nombres como suenan si pueden leerse mal. Evita palabras que se confundan al oído. No uses «trastero» ni «todo entra» (se oyen «trasero» y «hembra»).

## 2. Voz
Crea `guiones/AAAA-MM-DD-tema.json`, haz commit y push a `main`:
```json
{"voz": "VER voz.json", "estilo": "VER voz.json", "frases": ["párrafo 1", "párrafo 2"]}
```
GitHub Actions deja `voz/<mismo nombre>.wav` (o `.error.txt`). Haz `git pull` cada 30 s, hasta 20 min. **Nunca uses otra voz.** El límite gratuito ronda las 10 peticiones al día: gasta 1 o 2.

## 3. Tiempos
`pip install --break-system-packages skia-python soundfile "sherpa-onnx<2" pillow` y `python motor/tramos.py voz/X.wav`.
Compara lo que entiende el transcriptor con el guion. Si una frase cambia de sentido, reescríbela y genera la voz otra vez (máximo 3 veces al día).
Con esos tiempos escribe `plan.json` (formato en `cargar()` de `motor/base.py`). Pausas de 0,3 a 0,7 s; más si hay un gag. En `sub`, parte el texto con `|` en trozos de hasta 20 caracteres.

## 4. Vídeo
Fuera del repositorio, crea `video.py`: `sys.path.insert(0,".../motor")`, `import base as b; from base import *`, `cargar("plan.json")`, tus escenas y `principal(...)`. Todas las escenas son `f(c, t)` con `t` global; usa `T["clave"]` y `D["clave"]` para sincronizar. `motor/ejemplo_terapia.py` es un vídeo completo de referencia (autónomo, no lo importes).
- Personajes: `phone` (moods feliz, fiesta, susto, malo, miedo, revienta; `fat`, `cape`, `hat`), `terapeuta` (mueve la boca con la voz), `trash`, `abuela`, `card`.
- Escenarios: `consulta`+`divan`, `cocina`, `sala`, `noche`, `salon` (navideño: solo del 1 de diciembre al 6 de enero).
- Pantallas: `android`, `cabecera`, `fila`, `toque`, `globo`, `pildora_web`. Si el consejo es de Windows, dibuja una ventana de ordenador en lugar del móvil.
- Dibuja **al menos dos cosas nuevas** cada día (objeto, personaje o escenario).
- Nada de logotipos, iconos ni interfaces copiadas de marcas. Interfaz inventada con los textos reales de los menús.
- Nada de fondos de rayos ni manos con dedos.
- Nada importante por encima de y=230, por debajo de y=1600 ni a la derecha de x=960. Los subtítulos ocupan de y=230 a y=420: no pongas dibujos ahí.
- Portada: titular de 2 líneas y hasta 5 palabras, con `text(..., WH, 38)`.

`python video.py muestra` crea `muestra.png`: mírala y corrige solapes, textos cortados y cosas fuera de sitio. Luego `python video.py video`.

## 5. Publicar
1. Copia el MP4 y el JPG a `reels/AAAA-MM-DD-tema.*`, commit y push. Borra de `reels/` los vídeos de más de 7 días.
2. Metricool: `createScheduledPost`, marca 9458081, 21:00 Europe/Madrid, **una sola publicación para Instagram (@julian.soporte) y TikTok**: `providers` `instagram` y `tiktok`; `instagramData` con tipo REEL, `showReelOnFeed` true e `isAiGenerated` true; `tiktokData` con `title` (obligatorio, el titular corto del Reel), `privacyOption` `PUBLIC_TO_EVERYONE` e `isAigc` true. Con `media` y `videoThumbnailUrl` en `https://raw.githubusercontent.com/julian-lopez-dev/reels-informaticajulian/main/reels/...`.
3. Antes, mira `getScheduledPosts` de hoy: si ya hay un Reel a las 21:00, no programes otro.
4. Texto: gancho, pasos en una o dos frases, enlace en el perfil, una pregunta y de 3 a 5 hashtags. Sin emojis.
