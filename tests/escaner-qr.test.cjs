const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { runInNewContext } = require("node:vm");

const referencia = "CAFE-CANJE:123e4567-e89b-12d3-a456-426614174000";
const turnos = () => new Promise((resolver) => setImmediate(resolver));

function entorno({ seguro = true, obtener, api = true, dosCamaras = false } = {}) {
  class Elemento extends EventTarget {
    constructor() { super(); this.dataset = {}; }
    focus() {}
    setAttribute() {}
    replaceChildren(...opciones) { this.options = opciones; }
    jugar(evento = "click") { this.dispatchEvent(new Event(evento)); }
  }
  const elementos = new Map();
  for (const nombre of ["escaner", "abrir-escaner", "video-escaner", "estado-escaner", "cancelar-escaner", "camara-escaner", "verificar-canje"]) {
    elementos.set(`[data-${nombre}]`, new Elemento());
  }
  const ventana = new EventTarget();
  ventana.isSecureContext = seguro;
  const documento = new EventTarget();
  documento.querySelector = (selector) => elementos.get(selector);
  documento.createElement = () => ({
    getContext: () => ({ drawImage() {}, getImageData: () => ({ data: [] }) }),
  });
  const video = elementos.get("[data-video-escaner]");
  Object.assign(video, { play: async () => {}, pause() {}, readyState: 2, videoWidth: 640, videoHeight: 480 });
  const formulario = elementos.get("[data-verificar-canje]");
  const envios = [];
  formulario.elements = { referencia: new Elemento() };
  formulario.querySelector = () => new Elemento();
  formulario.requestSubmit = () => {
    if (formulario.dispatchEvent(new Event("submit", { cancelable: true }))) {
      envios.push({ referencia: formulario.elements.referencia.value, pista: pista.readyState });
    }
  };
  const pista = new EventTarget();
  Object.assign(pista, {
    readyState: "live", stop() { this.readyState = "ended"; },
    getSettings() { return { deviceId: "principal" }; },
  });
  const flujo = { getTracks: () => [pista], getVideoTracks: () => [pista] };
  const solicitudes = [];
  const medias = {
    getUserMedia(restricciones) { solicitudes.push(restricciones); return obtener ? obtener(flujo) : Promise.resolve(flujo); },
    enumerateDevices: async () => [
      { kind: "videoinput", deviceId: "principal", label: "Principal" },
      ...(dosCamaras ? [{ kind: "videoinput", deviceId: "segunda", label: "Segunda" }] : []),
    ],
  };
  const callbacks = new Map();
  let siguiente = 0;
  let qr = null;
  ventana.jsQR = () => qr && { data: qr };
  runInNewContext(readFileSync("estaticos/escaner-qr.js", "utf8"), {
    window: ventana, document: documento, navigator: { mediaDevices: api ? medias : undefined }, Option: class {},
    setTimeout(fn) { callbacks.set(++siguiente, fn); return siguiente; },
    clearTimeout(id) { callbacks.delete(id); },
  });
  const buscar = (nombre) => elementos.get(`[data-${nombre}]`);
  const fotograma = (valor) => {
    qr = valor;
    const candidato = callbacks.entries().next().value;
    assert.ok(candidato, "El escáner programó un fotograma");
    callbacks.delete(candidato[0]);
    return candidato[1];
  };
  return { buscar, ventana, documento, envios, pista, video, solicitudes, fotograma, callbacks };
}

test("CP-067/068/069/071/078/085: gesto explícito, URL ajena y un único POST sin cámara activa", async () => {
  const e = entorno();
  assert.equal(e.solicitudes.length, 0);
  e.buscar("abrir-escaner").jugar();
  await turnos();
  assert.equal(e.solicitudes[0].audio, false);
  assert.equal(e.solicitudes[0].video.facingMode.ideal, "environment");
  e.fotograma("https://example.invalid/recompensa")();
  assert.match(e.buscar("estado-escaner").textContent, /no corresponde/);
  assert.deepEqual(e.envios, []);
  e.fotograma(referencia + "\n")();
  assert.deepEqual(e.envios, []);
  const repetir = e.fotograma(referencia);
  repetir();
  repetir();
  e.buscar("verificar-canje").requestSubmit();
  assert.deepEqual(e.envios, [{ referencia, pista: "ended" }]);
  assert.equal(e.video.srcObject, null);
});

test("CP-077: si se cancela esperando permiso, se detiene la pista que llega tarde", async () => {
  let resolver;
  const e = entorno({ obtener: (flujo) => new Promise((ok) => { resolver = () => ok(flujo); }) });
  e.buscar("abrir-escaner").jugar();
  e.buscar("cancelar-escaner").jugar();
  resolver();
  await turnos();
  assert.equal(e.pista.readyState, "ended");
  assert.notEqual(e.buscar("escaner").hidden, false);
  assert.equal(e.callbacks.size, 0);
  assert.equal(e.buscar("abrir-escaner").disabled, false);
});

test("CP-081: ocultar la página o salir libera el stream", async () => {
  for (const evento of ["visibilitychange", "pagehide"]) {
    const e = entorno();
    e.buscar("abrir-escaner").jugar();
    await turnos();
    e.documento.hidden = true;
    (evento === "pagehide" ? e.ventana : e.documento).dispatchEvent(new Event(evento));
    assert.equal(e.pista.readyState, "ended");
    assert.equal(e.callbacks.size, 0);
  }
});

test("CP-074/075/076/082: fallos recuperables dejan disponible el formulario manual", async () => {
  for (const [opciones, mensaje] of [
    [{ seguro: false }, /localhost o una conexión HTTPS segura/],
    [{ api: false }, /navegador/],
    ...[["NotAllowedError", /denegado/], ["NotFoundError", /No se encontró/], ["NotReadableError", /ocupada/]]
      .map(([name, texto]) => [{ obtener: () => Promise.reject({ name }) }, texto]),
  ]) {
    const e = entorno(opciones);
    e.buscar("abrir-escaner").jugar();
    await turnos();
    assert.match(e.buscar("estado-escaner").textContent, mensaje);
    assert.notEqual(e.buscar("verificar-canje").hidden, true);
    assert.deepEqual(e.envios, []);
  }
});

test("Seleccionar otra cámara apaga primero la pista anterior y usa el dispositivo elegido", async () => {
  const e = entorno({ dosCamaras: true });
  e.buscar("abrir-escaner").jugar();
  await turnos();
  const selector = e.buscar("camara-escaner");
  assert.equal(selector.hidden, false);
  selector.value = "segunda";
  selector.jugar("change");
  assert.equal(e.pista.readyState, "ended");
  assert.equal(e.solicitudes[1].video.deviceId.exact, "segunda");
  await turnos();
});
