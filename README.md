# Ichi-chan Estudio para Windows

Prueba privada de seguimiento con cámara y avatar 3D. Incluye salida transparente para OBS Studio y captura PNG.

## Probar sin instalar Git

1. Acepta la invitación a GitHub e inicia sesión. [Descarga el ZIP](https://github.com/Naytzav/ichi-chan-estudio-pc/archive/refs/heads/main.zip) y selecciona **Extraer todo** en Windows.
2. Necesitas Chrome o Edge con WebGL 2 y [Python 3.9 o posterior](https://www.python.org/downloads/windows/). Si instalas Python, activa **Add Python to PATH**. No necesitas paquetes de pip.
3. Abre **Iniciar.cmd** dentro de la carpeta extraída. Deja la consola abierta durante la prueba.
4. Permite la cámara, mira al frente y pulsa **Calibrar**. Prueba a girar la cabeza y levantar las manos. Si no hay seguimiento, comprueba que otra aplicación no esté usando la cámara.

## Superponer el avatar en OBS Studio

Pulsa **OBS → Activar modo OBS → Copiar URL** en el estudio. En OBS Studio, agrega **Fuentes → + → Navegador**, deja **Archivo local** desmarcado, pega la URL y configura 720 de ancho y 1280 de alto. Coloca la fuente encima del juego o del vídeo.

Mantén abierto y visible el estudio. La cuadrícula es una guía local. La fuente solo muestra el avatar, sin controles, cámara ni sonido. Si queda vacía, comprueba que aparece **Salida activa** y que la URL coincide con la del panel. Para una imagen fija, usa **Guardar PNG** y añade el archivo como fuente **Imagen**.

## Privacidad y uso

El servidor escucha en el propio PC. Las voces pueden requerir descarga. La carpeta local `perfil_navegador` guarda preferencias y permisos. No la compartas.

Avatar Ichi-chan de **naytzav**. Uso autorizado para esta prueba privada. No redistribuyas el modelo ni el paquete.
