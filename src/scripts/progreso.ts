/** Todo el progreso vive en este navegador. Nada sale de aquí. */
export const PIDE: Record<number, number[]> = { 1: [], 2: [1], 3: [2], 4: [2], 5: [2], 6: [5], 7: [5], 8: [5] };
export const MIN_PALABRAS = 20;
const CLAVE = 'ml-manos-v1';

export interface Progreso {
  codigos: Record<string, string>;
  respuestas: Record<string, string>;
  notas: Record<string, string>;
  predicciones: Record<string, Record<string, string>>;
  pistas: Record<string, number>;
}
const vacio = (): Progreso => ({ codigos: {}, respuestas: {}, notas: {}, predicciones: {}, pistas: {} });
let memoria: Progreso | null = null;
let falla = false;

export function leer(): Progreso {
  if (memoria) return memoria;
  try { memoria = { ...vacio(), ...JSON.parse(localStorage.getItem(CLAVE) ?? '{}') }; }
  catch { memoria = vacio(); }
  return memoria!;
}
/** Vuelve a leer antes de escribir, por si hay otra pestaña abierta. */
export function guardar(cambio: (p: Progreso) => void): boolean {
  if (!falla) memoria = null;
  const p = leer();
  cambio(p);
  try { localStorage.setItem(CLAVE, JSON.stringify(p)); falla = false; }
  catch { falla = true; }
  document.dispatchEvent(new CustomEvent('progreso'));
  return !falla;
}
addEventListener('storage', (e) => {
  if (e.key === CLAVE) { memoria = null; document.dispatchEvent(new CustomEvent('progreso')); }
});

export const palabras = (t = '') => (t.trim() ? t.trim().split(/\s+/).length : 0);
export const codigoOk = (n: number) => Boolean(leer().codigos[n]);
export const respuestaOk = (n: number) => palabras(leer().respuestas[n]) >= MIN_PALABRAS;
export const aprobado = (n: number) => codigoOk(n) && respuestaOk(n);
export const abierto = (n: number) => PIDE[n].every(aprobado);

export async function sha256(t: string): Promise<string> {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
}

/** Valida una copia descargada antes de aceptarla. */
export function importar(texto: string): boolean {
  try {
    const d = JSON.parse(texto);
    if (d?.app !== CLAVE || typeof d.progreso !== 'object') return false;
    const limpio = vacio();
    for (const k of ['codigos', 'respuestas', 'notas'] as const)
      for (const n of Object.keys(PIDE)) if (typeof d.progreso[k]?.[n] === 'string') limpio[k][n] = d.progreso[k][n];
    for (const n of Object.keys(PIDE)) {
      if (Number.isInteger(d.progreso.pistas?.[n])) limpio.pistas[n] = d.progreso.pistas[n];
      const pr = d.progreso.predicciones?.[n];
      if (pr && typeof pr === 'object')
        limpio.predicciones[n] = Object.fromEntries(Object.entries(pr).map(([a, b]) => [a, String(b)]));
    }
    return guardar((p) => Object.assign(p, limpio));
  } catch { return false; }
}
export const exportar = () => JSON.stringify({ app: CLAVE, fecha: new Date().toISOString(), progreso: leer() }, null, 1);

export function descargar(nombre: string, texto: string, tipo: string) {
  const url = URL.createObjectURL(new Blob([texto], { type: tipo }));
  const a = Object.assign(document.createElement('a'), { href: url, download: nombre });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
/** Guarda un cuadro de texto mientras escribes. */
export function autoguardar(t: HTMLTextAreaElement, campo: 'notas' | 'respuestas', n: () => number, listo?: (ok: boolean) => void) {
  let espera = 0;
  const ya = () => { clearTimeout(espera); espera = 0; listo?.(guardar((p) => { p[campo][n()] = t.value; })); };
  t.addEventListener('input', () => { clearTimeout(espera); espera = window.setTimeout(ya, 400); });
  t.addEventListener('blur', () => espera && ya());
  addEventListener('pagehide', () => espera && ya());
}
