(() => {
  const panel = document.querySelector("[data-escaner]");
  if (!panel) return;

  const abrir = document.querySelector("[data-abrir-escaner]");
  const cancelar = document.querySelector("[data-cancelar-escaner]");
  const camara = document.querySelector("[data-camara-escaner]");
  const video = document.querySelector("[data-video-escaner]");
  const vista = document.querySelector("[data-vista-escaner]");
  const aviso = document.querySelector("[data-estado-escaner]");
  const formulario = document.querySelector("[data-verificar-canje]");
  const verificar = formulario.querySelector('button[type="submit"]');
  const medios = navigator.mediaDevices;
  const referenciaCafe = /^CAFE-CANJE:[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}(?![\s\S])/;
  const lienzo = document.createElement("canvas");
  const pincel = lienzo.getContext("2d", { willReadFrequently: true });
  lienzo.width = lienzo.height = 480;

  let generacion = 0;
  let esperando = false;
  let enviando = false;
  let flujo = null;
  let captura;
  let estado = "INACTIVO";

  function informar(nuevoEstado, mensaje = "") {
    estado = nuevoEstado;
    panel.dataset.estado = nuevoEstado;
    if (aviso.textContent !== mensaje) aviso.textContent = mensaje;
  }

  function soltar(fuente) {
    for (const pista of fuente?.getTracks() ?? []) pista.stop();
  }

  function liberar() {
    generacion++;
    clearTimeout(captura);
    soltar(flujo);
    flujo = null;
    video.pause();
    video.srcObject = null;
    if (vista) vista.hidden = true;
    pincel?.clearRect?.(0, 0, lienzo.width, lienzo.height);
  }

  function cerrar(mensaje = "", nuevoEstado = "INACTIVO", enfocar = false) {
    liberar();
    panel.hidden = true;
    camara.hidden = true;
    abrir.disabled = esperando || enviando;
    abrir.setAttribute("aria-expanded", "false");
    informar(nuevoEstado, mensaje);
    if (enfocar) (esperando ? formulario.elements.referencia : abrir).focus();
  }

  function errorCamara(error) {
    const mensajes = {
      NotAllowedError: "Se ha denegado el acceso a la cámara.",
      NotFoundError: "No se encontró una cámara disponible.",
      OverconstrainedError: "La cámara seleccionada ya no está disponible.",
      NotReadableError: "La cámara está ocupada o no se puede iniciar.",
      AbortError: "No se pudo iniciar la cámara.",
    };
    cerrar((mensajes[error?.name] || "No se pudo utilizar la cámara.") +
      " Puedes introducir la referencia manualmente.", "ERROR", true);
  }

  function leer(turno) {
    if (generacion !== turno || estado !== "ESCANEANDO") return;
    try {
      if (video.readyState >= 2 && video.videoWidth && video.videoHeight) {
        // El recorte coincide con el cuadrado visible (object-fit: cover).
        const lado = Math.min(video.videoWidth, video.videoHeight);
        pincel.drawImage(video, (video.videoWidth - lado) / 2, (video.videoHeight - lado) / 2,
          lado, lado, 0, 0, lienzo.width, lienzo.height);
        const imagen = pincel.getImageData(0, 0, lienzo.width, lienzo.height);
        const codigo = window.jsQR(imagen.data, imagen.width, imagen.height, { inversionAttempts: "dontInvert" });
        if (codigo) {
          if (referenciaCafe.test(codigo.data)) {
            liberar();
            informar("PROCESANDO", "Código detectado. Verificando el comprobante…");
            camara.hidden = true;
            cancelar.disabled = true;
            formulario.elements.referencia.value = codigo.data;
            formulario.requestSubmit();
            return;
          }
          informar("ESCANEANDO", "El código QR no corresponde a un comprobante de Café Rewards");
        }
      }
    } catch (error) {
      errorCamara(error);
      return;
    }
    captura = setTimeout(() => leer(turno), 140);
  }

  async function listarCamaras(turno, idActual) {
    if (typeof medios.enumerateDevices !== "function") return;
    try {
      const dispositivos = (await medios.enumerateDevices()).filter(
        (dispositivo) => dispositivo.kind === "videoinput" && dispositivo.deviceId,
      );
      if (generacion !== turno || dispositivos.length < 2) return;
      const opciones = dispositivos.map((dispositivo, indice) =>
        new Option(dispositivo.label || `Cámara ${indice + 1}`, dispositivo.deviceId));
      camara.replaceChildren(new Option("Cámara automática", ""), ...opciones);
      camara.value = dispositivos.some(({ deviceId }) => deviceId === idActual) ? idActual : "";
      camara.hidden = false;
    } catch {
      // La cámara activa sigue siendo utilizable si el navegador no permite enumerar otras.
    }
  }

  async function iniciar(idCamara = "") {
    if (esperando || enviando || estado === "PROCESANDO") return;
    if (!window.isSecureContext) {
      cerrar("Para utilizar la cámara necesitas acceder mediante localhost o una conexión HTTPS segura. Puedes introducir la referencia manualmente", "ERROR");
      return;
    }
    if (typeof medios?.getUserMedia !== "function" || !pincel || typeof window.jsQR !== "function" ||
        typeof formulario.requestSubmit !== "function") {
      cerrar("No se puede usar el escáner en este navegador. Puedes introducir la referencia manualmente.", "ERROR");
      return;
    }

    liberar();
    const turno = generacion;
    esperando = true;
    abrir.disabled = true;
    abrir.setAttribute("aria-expanded", "true");
    camara.hidden = true;
    cancelar.disabled = false;
    panel.hidden = false;
    cancelar.focus();
    informar("SOLICITANDO_PERMISO", "Esperando acceso a la cámara…");

    try {
      const videoSolicitado = idCamara ? { deviceId: { exact: idCamara } } : { facingMode: { ideal: "environment" } };
      const fuente = await medios.getUserMedia({ video: videoSolicitado, audio: false });
      if (generacion !== turno) {
        soltar(fuente);
        return;
      }
      flujo = fuente;
      const pista = fuente.getVideoTracks()[0];
      if (!pista || pista.readyState === "ended") throw { name: "NotReadableError" };
      pista.addEventListener("ended", () => {
        if (generacion === turno) errorCamara({ name: "NotReadableError" });
      }, { once: true });
      video.srcObject = fuente;
      await video.play();
      if (generacion !== turno) return;
      if (vista) vista.hidden = false;
      informar("ESCANEANDO", "Buscando un código QR…");
      void listarCamaras(turno, pista.getSettings?.().deviceId || idCamara);
      captura = setTimeout(() => leer(turno), 0);
    } catch (error) {
      if (generacion === turno) errorCamara(error);
    } finally {
      esperando = false;
      abrir.disabled = !panel.hidden || enviando;
    }
  }

  abrir.hidden = false;
  abrir.addEventListener("click", () => void iniciar());
  cancelar.addEventListener("click", () => cerrar("Escaneo cancelado. Puedes introducir la referencia manualmente.", "INACTIVO", true));
  camara.addEventListener("change", () => void iniciar(camara.value));
  panel.addEventListener("keydown", (evento) => {
    if (evento.key === "Escape" && estado !== "PROCESANDO") cancelar.click();
  });
  formulario.addEventListener("submit", (evento) => {
    if (enviando) {
      evento.preventDefault();
      return;
    }
    enviando = true;
    verificar.disabled = true;
    if (estado !== "PROCESANDO") cerrar();
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden && !panel.hidden && estado !== "PROCESANDO") cerrar();
  });
  window.addEventListener("pagehide", () => {
    enviando = false;
    verificar.disabled = false;
    cerrar();
  });
})();
