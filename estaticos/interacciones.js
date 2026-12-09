const registro = document.querySelector("#registro");
const accesoCompra = document.querySelector("#abrir-compra");
const formularioCompra = document.querySelector("#formulario-compra");

if (!registro || registro.hidden) {
  document.querySelector("#confirmacion-compra")?.focus({ preventScroll: true });
}

if (formularioCompra) {
  const importe = formularioCompra.querySelector("#importe");
  const estimacion = formularioCompra.querySelector(".estimacion");
  const resultado = formularioCompra.querySelector("#puntos-estimados");

  function estimarPuntos() {
    const valor = importe.value.trim();
    const partes = /^([0-9]{1,10})(?:[.,]([0-9]{1,2}))?$/.exec(valor);
    const entero = partes ? Number(partes[1]) : 0;
    const centavos = partes ? Number((partes[2] || "").padEnd(2, "0")) : 0;
    resultado.value = entero || centavos ? String(Math.floor(entero / 10)) : "—";
  }

  importe.addEventListener("input", estimarPuntos);
  estimarPuntos();
  estimacion.hidden = false;

  const confirmar = formularioCompra.querySelector('button[type="submit"]');
  const cancelar = formularioCompra.querySelector("#cancelar-compra");
  const estadoEnvio = formularioCompra.querySelector("#estado-envio");
  const etiquetaConfirmar = confirmar.textContent;
  let enviando = false;
  formularioCompra.addEventListener("submit", (evento) => {
    if (enviando) {
      evento.preventDefault();
      return;
    }
    enviando = true;
    confirmar.disabled = true;
    cancelar.setAttribute("aria-disabled", "true");
    confirmar.textContent = "Registrando…";
    estadoEnvio.textContent = "Registrando la compra.";
  });
  cancelar.addEventListener("click", (evento) => {
    if (enviando) evento.preventDefault();
  });
  // Al volver desde la caché de navegación no hay ninguna solicitud pendiente.
  window.addEventListener("pageshow", (evento) => {
    if (!evento.persisted) return;
    enviando = false;
    confirmar.disabled = false;
    cancelar.removeAttribute("aria-disabled");
    confirmar.textContent = etiquetaConfirmar;
    estadoEnvio.textContent = "";
  });

  if (typeof HTMLDialogElement !== "undefined" && HTMLDialogElement.prototype.showModal) {
    const mostrarDeInicio = !registro.hidden;
    const dialogo = document.createElement("dialog");
    const titulo = registro.querySelector("#titulo-registro");
    dialogo.className = "hoja";
    dialogo.setAttribute("aria-labelledby", titulo.id);
    registro.before(dialogo);
    dialogo.append(registro);
    registro.hidden = false;

    function abrir(movimiento, destino) {
      if (dialogo.open) return;
      dialogo.toggleAttribute("data-sin-movimiento", !movimiento);
      destino.setAttribute("autofocus", "");
      dialogo.showModal();
      destino.focus({ preventScroll: destino === titulo });
      destino.removeAttribute("autofocus");
    }

    accesoCompra.addEventListener("click", (evento) => {
      if (evento.ctrlKey || evento.metaKey || evento.altKey || evento.shiftKey) return;
      evento.preventDefault();
      abrir(evento.detail > 0, titulo);
    });
    cancelar.addEventListener("click", (evento) => {
      if (evento.ctrlKey || evento.metaKey || evento.altKey || evento.shiftKey) return;
      evento.preventDefault();
      if (enviando) return;
      if (evento.detail === 0) dialogo.dataset.sinMovimiento = "";
      dialogo.close();
    });
    dialogo.addEventListener("cancel", (evento) => {
      if (enviando) {
        evento.preventDefault();
      } else {
        dialogo.dataset.sinMovimiento = "";
      }
    });
    dialogo.addEventListener("close", () => accesoCompra.focus());
    if (mostrarDeInicio) {
      const destino = registro.querySelector('[aria-invalid="true"], .mensaje-error') || titulo;
      abrir(false, destino);
    }
  }
} else {
  document.querySelector('#codigo[aria-invalid="true"]')?.focus();
}

const comprobante = document.querySelector("[data-comprobante-canje]");
if (document.body.classList.contains("cliente-app")) {
  const aviso = document.querySelector("[data-confirmacion], [aria-invalid='true']");
  if (!comprobante) aviso?.focus({ preventScroll: true });

  for (const formulario of document.querySelectorAll("form[data-envio]")) {
    formulario.addEventListener("submit", (evento) => {
      if (formulario.hasAttribute("aria-busy")) {
        evento.preventDefault();
        return;
      }
      formulario.setAttribute("aria-busy", "true");
      const boton = evento.submitter || formulario.querySelector('button[type="submit"]');
      if (boton) {
        boton.disabled = true;
        boton.textContent = formulario.dataset.envio;
      }
    });
  }

  // La navegación Atrás no debe volver a mostrar un perfil de una sesión anterior.
  window.addEventListener("pagehide", (evento) => {
    if (evento.persisted && document.body.classList.contains("cliente-app--sesion")) {
      document.body.style.visibility = "hidden";
    }
  });
  window.addEventListener("pageshow", (evento) => {
    if (evento.persisted) window.location.reload();
  });
}

if (comprobante && typeof HTMLDialogElement !== "undefined" && HTMLDialogElement.prototype.showModal) {
  const dialogo = document.createElement("dialog");
  dialogo.className = "hoja cliente-hoja";
  dialogo.setAttribute("data-sin-movimiento", "");
  for (const atributo of ["aria-labelledby", "aria-describedby"]) {
    dialogo.setAttribute(atributo, comprobante.getAttribute(atributo));
    comprobante.removeAttribute(atributo);
  }
  const cerrar = comprobante.querySelector("[data-cerrar-comprobante]");
  comprobante.before(dialogo);
  comprobante.classList.remove("cliente-comprobante--en-linea");
  dialogo.append(comprobante);
  cerrar.addEventListener("click", (evento) => {
    if (evento.metaKey || evento.ctrlKey || evento.shiftKey || evento.altKey) return;
    evento.preventDefault();
    dialogo.close();
  });
  dialogo.addEventListener("close", () => {
    history.replaceState(history.state, "", cerrar.href);
    document.querySelector("[data-confirmacion]")?.focus({ preventScroll: true });
  });
  dialogo.showModal();
  comprobante.querySelector("h2").focus({ preventScroll: true });
}

const dialogoCanje = document.querySelector("[data-dialogo-canje]");
if (typeof dialogoCanje?.showModal === "function") {
  const formulario = dialogoCanje.querySelector("form");
  const titulo = dialogoCanje.querySelector("[data-canje-nombre]");
  const imagen = dialogoCanje.querySelector("[data-canje-imagen]");
  const cancelar = dialogoCanje.querySelector("[data-cancelar-canje]");
  let origen;

  for (const enlace of document.querySelectorAll("[data-elegir-canje]")) {
    enlace.setAttribute("aria-haspopup", "dialog");
    enlace.addEventListener("click", (evento) => {
      if (evento.metaKey || evento.ctrlKey || evento.shiftKey || evento.altKey) return;
      evento.preventDefault();
      if (dialogoCanje.open) return;
      origen = enlace;
      const { nombre, descripcion, costo, restante, recompensa, operacion } = enlace.dataset;
      titulo.textContent = nombre;
      imagen.src = enlace.dataset.imagen;
      dialogoCanje.querySelector("[data-canje-descripcion]").textContent = descripcion;
      dialogoCanje.querySelector("[data-canje-costo]").textContent = costo;
      dialogoCanje.querySelector("[data-canje-restante]").textContent = restante;
      formulario.elements.recompensa_id.value = recompensa;
      formulario.elements.operacion.value = operacion;
      formulario.elements.costo_confirmado.value = costo;
      dialogoCanje.toggleAttribute("data-sin-movimiento", evento.detail === 0);
      dialogoCanje.showModal();
      titulo.focus({ preventScroll: true });
    });
  }

  cancelar.addEventListener("click", (evento) => {
    evento.preventDefault();
    if (formulario.hasAttribute("aria-busy")) return;
    dialogoCanje.toggleAttribute("data-sin-movimiento", evento.detail === 0);
    dialogoCanje.close();
  });
  dialogoCanje.addEventListener("cancel", (evento) => {
    if (formulario.hasAttribute("aria-busy")) evento.preventDefault();
    else dialogoCanje.setAttribute("data-sin-movimiento", "");
  });
  dialogoCanje.addEventListener("close", () => origen?.focus({ preventScroll: true }));
}

const referenciaCanje = document.querySelector("[data-referencia-canje]");
if (referenciaCanje && navigator.clipboard?.writeText) {
  const copiar = referenciaCanje.querySelector("[data-copiar-referencia]");
  const aviso = referenciaCanje.querySelector("[data-copia-estado]");
  const codigo = referenciaCanje.querySelector("code");
  copiar.hidden = false;
  copiar.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(codigo.textContent);
      aviso.textContent = "Referencia copiada.";
    } catch {
      aviso.textContent = "No se pudo copiar. Selecciona la referencia y cópiala manualmente.";
    }
  });
}
