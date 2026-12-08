# Reels de las apps de Javertix

Vídeos cortos (20-30 s) de nuestras apps grabadas **de verdad** en un emulador de Android, con la voz de Álex,
subtítulos y el mismo estilo que los reels de Javertix. Van aparte del calendario de Javertix: **uno al día a las 21:00**.
Se publican solos en Instagram, Facebook y YouTube Shorts, y van a los **borradores de TikTok** (solo hay que darle a publicar).

## Cómo funciona

```
PC de Javi (grabador)                       repo blog-noticias                    tarea diaria (nube)
─────────────────────                       ──────────────────                    ───────────────────
cada 30 min: lee apps.json  ─────────────►  redes/apps/apps.json, flujos/
por cada ángulo sin grabación disponible:
  emulador + app + recorrido de Maestro
  con datos aleatorios, grabando pantalla
  sube mp4 + json (tiempo de cada paso) ──►  redes/apps/grabaciones/   ─────────►  elegir.py: qué app y ángulo toca
                                                                                  escribe el guion (voz + escenas)
                                                                                  crear.py → video.py: monta el reel
                                            redes/feed.json + redes/img/ ◄──────  a las 21:00; borra la grabación usada
la web publica a su hora (como los demás)
```

- **Grabador** (`Escritorio\proyectos\_videos-apps` en el PC de Javi): tarea de Windows que arranca al iniciar sesión.
  Abre el emulador (Pixel_8) solo cuando hay algo que grabar y lo apaga a los 10 minutos. Si el PC está apagado, no se
  graba, pero quedan grabaciones de reserva (una por ángulo).
- **Una grabación sirve para un vídeo**: al usarse se borra y el grabador hace otra nueva, con otros datos aleatorios
  (nombres, importes, listas…). Así cada vídeo enseña cosas distintas aunque el recorrido sea el mismo.
- Las grabaciones de más de 21 días se borran (`elegir.py --limpiar`).

## Varios vídeos por app

Cada app tiene varios **ángulos** en `apps.json` (un recorrido de Maestro cada uno: crear un sorteo, destapar la chistera…).
Y cada ángulo da para muchos vídeos distintos, porque el guion se escribe cada vez con un **gancho y un enfoque diferente**:

- **Problema → solución**: «¿Siempre hay alguien que se entera de a quién le toca?»
- **En X segundos**: «Monta el amigo invisible en 30 segundos».
- **Comparativa**: «Así lo hacíais (papelitos en un bol) / así se hace ahora».
- **Lista de trucos**: tres cosas que no sabías que podía hacer.
- **Historia**: «Cena de Navidad, 8 personas, 1 tramposo…».
- **Pregunta al público**: «¿Tú pones presupuesto o no?» (para comentarios).

La tarea diaria mira `historial.json` para no repetir enfoque con la misma app y rota así: la app con
`prioridad_hasta` vigente sale un día sí y otro no; el resto, la que hace más que no sale.

## Escena `pantalla` (la app grabada)

```json
{"texto": "Le pones nombre, eliges el estilo y el presupuesto.",
 "visual": {"tipo": "pantalla", "titulo": "EN DOS", "destacar": "MINUTOS",
            "grabacion": "chistera-crear-sorteo-20261208-0210", "paso": "nombre", "hasta": "presupuesto"}}
```

- `grabacion`: id de `grabaciones/` (sin extensión). `paso` / `hasta`: etiquetas (`label:`) del recorrido; el vídeo de la app
  empieza en `paso` y se acelera solo (×1 a ×6) para llegar a `hasta` cuando acaba la frase. Sin `hasta`, va a velocidad real.
- `titulo` + `destacar`: máx. 26 caracteres, una línea encima del móvil. Subtítulos debajo. La mascota no sale en estas escenas.
- `cierre` admite `boton` (por defecto «SÍGUENOS»): en las apps en pruebas, «COMENTA «QUIERO»».
- Un reel de app: gancho (`gancho` o `escena`) → 2-4 `pantalla` → opcional `lista`/`cifra` → `cierre`. 60-105 palabras.

## Añadir una app nueva

1. **Instalarla en el emulador**: si está en Play (aunque sea en pruebas), instálala desde Play en el emulador con tu cuenta.
   Si no, deja el **APK completo** (el universal, no el de Play de 13 MB) en `_videos-apps\apks` y ponlo en `apk`.
2. **Añadirla a `apps.json`**: `id`, `nombre`, `paquete`, `estado` (`pruebas`, `produccion`, `desarrollo`), `resumen`,
   `cta`, `hashtags`, `web` y sus `angulos`.
3. **Un recorrido por ángulo** en `flujos/<app>/<angulo>.yaml` (Maestro), con `runScript: ../_datos.js` al principio
   para los datos aleatorios y `label:` en los pasos importantes (son los que luego usa el guion).
   `launchApp: clearState: true` para empezar siempre limpia. Nada de datos reales.
4. Hacer push. En menos de 30 minutos el grabador lo graba solo y desde el día siguiente entra en la rotación.

En la práctica: pídeselo a Claude («añade la app X a los vídeos») con el APK o el enlace de Play; Claude mira las pantallas
con el grabador (trabajos `jerarquia` en la cola local), escribe los recorridos, los prueba y lo sube.

## Probar a mano (en el PC)

Deja un `.json` en `_videos-apps\cola`:
`{ "id": "prueba-x", "paquete": "app.javertix.chistera", "flujo": "flujos/chistera/destape.yaml", "segundos": 150 }`
→ el vídeo sale en `salida\prueba-x.mp4`. Otros trabajos: `{"id": "...", "tipo": "captura"}` (captura de pantalla),
`{"id": "...", "tipo": "jerarquia", "paquete": "...", "abrir": true}` (lo que hay en pantalla, para escribir recorridos).
