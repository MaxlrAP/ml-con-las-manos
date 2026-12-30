import pistas from './pistas.json';

export interface Capitulo {
  n: number; titulo: string; hace: string; intro: string; fecha: string;
  pide: number[]; colab: boolean; comandos: string; pregunta: string;
  /** SHA-256 del código que entrega revisar.py */
  codigo: string; pistas: string[];
}

const base: Omit<Capitulo, 'pistas'>[] = [
  { n: 1, titulo: 'El consumo de un Mazda RX-7', hace: 'Tu primer modelo y su primer gran error.', fecha: '4–10 ene',
    intro: 'Entrenas con autos de los años 70 y 80, y le pides al modelo el consumo de un RX-7 que nunca vio. Va a fallar, y la razón es la mejor lección.',
    pide: [], colab: true, comandos: 'uv run p1_consumo.py\nuv run revisar.py 1',
    pregunta: '¿Por qué el modelo con menor error medio es el que más falla con el RX-7?',
    codigo: '0e102412b333761c8141c6cb95a0ac0e473f750fde04186c8cda17374dd2523b' },
  { n: 2, titulo: 'Detector de tumores', hace: 'Eliges qué error es más grave.', fecha: '11–17 ene',
    intro: 'Clasificas 569 tumores de mama como malignos o benignos. Aquí decides tú qué error es más grave, y eso cambia el modelo.',
    pide: [1], colab: true, comandos: 'uv run p2_tumores.py\nuv run revisar.py 2',
    pregunta: '¿Qué umbral usarías en un tamizaje y cuál antes de una cirugía? ¿Por qué?',
    codigo: '27d4d0a3788b5d119c506381a919a0a1a66ea856ea5d0881369b737d920c3742' },
  { n: 3, titulo: 'Tu mano como control', hace: 'Gestos por webcam con tu propio dataset.', fecha: '18–24 ene',
    intro: 'Grabas tus gestos con la webcam y entrenas un modelo que los reconoce en vivo. Son los mismos que después leerás del músculo.',
    pide: [2], colab: false, comandos: 'uv run p3_grabar.py 1\nuv run p3_entrenar.py\nuv run p3_vivo.py\nuv run revisar.py 3',
    pregunta: '¿Qué aprendería el modelo si no normalizaras los puntos de la mano?',
    codigo: 'ab7f8442a7082e1492feb8685e0d32dc3c83bf4963e60460a0f613e6fe08ae97' },
  { n: 4, titulo: 'Tu primera red neuronal', hace: 'Busca neumonía en radiografías.', fecha: '25 ene–7 feb',
    intro: 'Entrenas una red que busca neumonía en 5856 radiografías de tórax pediátricas, reducidas a 28 × 28 píxeles.',
    pide: [2], colab: true, comandos: 'uv run p4_radiografias.py\nuv run revisar.py 4',
    pregunta: 'Explica con tus palabras qué hacen backward() y step().',
    codigo: '8249380e5cbe2730d37c84b8bb247b5dc99c5775277191dbff71fd20746d1613' },
  { n: 5, titulo: 'Señales musculares', hace: 'De la señal simulada a cuatro gestos.', fecha: '8–14 feb',
    intro: 'Conviertes una señal EMG (electromiografía, la actividad eléctrica del músculo) en reposo, puño, abrir y pellizco. Primero con señales simuladas.',
    pide: [2], colab: true, comandos: 'uv run p5_emg.py\nuv run revisar.py 5',
    pregunta: '¿Por qué mezclar ventanas vecinas da un acierto falso?',
    codigo: '639301c6936ad3bc754d9074db313b00592bb83ea3a56c68e3abe42b068c35a8' },
  { n: 6, titulo: 'Graba tu propio EMG', hace: 'Electromiografía con MyoWare y ESP32.', fecha: '15–28 feb',
    intro: 'Reemplazas las señales simuladas por las de tu antebrazo. EMG es electromiografía, la actividad eléctrica del músculo.',
    pide: [5], colab: false, comandos: 'uv run p6_grabar.py /dev/ttyUSB0 1\nuv run p6_entrenar.py\nuv run revisar.py 6',
    pregunta: '¿Qué cambió entre tu sesión 1 y tu sesión 2, y cómo lo notaste?',
    codigo: 'eb4b7ca184fa401960e57961bc4d547570ab5d28b4a46c907c1d2a928a13c815' },
  { n: 7, titulo: 'El modelo en el ESP32', hace: 'Tu gesto mueve un servo, sin laptop.', fecha: '1–14 mar',
    intro: 'El modelo sale de tu laptop y corre solo en el ESP32, que mueve un servo según tu gesto.',
    pide: [5], colab: false, comandos: 'uv run revisar.py 7\nuv run p7_exportar.py',
    pregunta: '¿Por qué Python y C++ deben calcular las características en el mismo orden?',
    codigo: 'c8cfba703245076974ab5ad5595fcec76a5155661a9cd6b2a4a841d42713fbfc' },
  { n: 8, titulo: 'Publica tu proyecto', hace: 'Tu clasificador como página web.', fecha: '15–21 mar',
    intro: 'Conviertes tu clasificador en una página donde cualquiera sube una grabación y ve el gesto detectado.',
    pide: [5], colab: false, comandos: 'uv run streamlit run app.py\nuv run revisar.py 8',
    pregunta: '¿Qué falla todavía en tu sistema y cómo lo mostrarías con honestidad?',
    codigo: '74e103a6f42c7cdc906aa94d8c4261062b29c906e9167c85fb9e3f1d4aacac9d' },
];

export const capitulos: Capitulo[] = base.map((c) => ({ ...c, pistas: pistas[String(c.n) as keyof typeof pistas] }));
