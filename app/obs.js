(() => {
  const el = id => document.getElementById(id);
  const panel = el('obsPanel'), url = el('obsUrl'), estado = el('obsEstado');
  let activo = false, foto = false, ocupado = false, ultimo = -Infinity;
  url.value = new URL('obs.html', location.href).href;
  el('bObs').onclick = () => panel.showModal();
  el('obsCerrar').onclick = () => panel.close();
  panel.oncancel = e => e.stopPropagation();
  panel.addEventListener('keydown', e => e.stopPropagation());
  el('obsCopiar').onclick = async () => {
    try {
      await navigator.clipboard.writeText(url.value);
      el('obsCopiar').textContent = 'URL copiada';
    } catch {
      url.select();
      el('obsCopiar').textContent = 'Pulsa Ctrl + C';
    }
  };
  function activar(valor) {
    activo = valor;
    document.body.classList.toggle('obs', activo);
    el('bObs').classList.toggle('on', activo);
    el('bObs').setAttribute('aria-pressed', activo);
    el('bVerde').disabled = activo;
    el('obsActivar').textContent = activo ? 'Desactivar modo OBS' : 'Activar modo OBS';
    estado.textContent = activo ? 'Esperando al avatar…' : 'Salida desactivada';
  }
  el('obsActivar').onclick = () => activar(!activo);
  el('obsPng').onclick = () => { foto = true; };
  function guardar(blob) {
    if (!blob) return;
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'Ichi-chan.png';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 10000);
  }
  async function publicar(blob) {
    try {
      if (!activo) return;
      if (!blob || !(await fetch('/obs-frame', {method:'POST', body:blob})).ok) throw Error();
      if (activo && estado.textContent !== 'Salida activa') estado.textContent = 'Salida activa';
    } catch {
      if (activo) {
        activar(false);
        estado.textContent = 'Sin conexión. Reinicia el lanzador de Ichi-chan.';
      }
    } finally { ocupado = false; }
  }
  // Capturar justo después del render, antes de que WebGL limpie el búfer.
  window.ichiOBS = {
    get transparente() { return activo || foto; },
    enviar(canvas) {
      if (foto) {
        foto = false;
        canvas.toBlob(guardar, 'image/png');
      }
      const ahora = performance.now();
      if (!activo || ocupado || ahora - ultimo < 32) return;
      ultimo = ahora;
      ocupado = true;
      canvas.toBlob(publicar, 'image/webp', 0.92);
    }
  };
})();
