# Machine learning con las manos

Libro web de ocho proyectos: del consumo de un Mazda RX-7 a un servo movido por señales musculares. La página enseña y desbloquea capítulos; el código se escribe en la laptop o en Google Colab.

| Carpeta | Qué hay |
| --- | --- |
| `src/content/capitulos/` | Los capítulos en MDX. Aquí se edita la teoría |
| `src/data/capitulos.ts` | Títulos, fechas, requisitos y preguntas |
| `src/components/` | Interactivos (umbral, ventana, votación, etc.) |
| `src/styles/global.css` | Paleta y estilos |
| `taller/` | Programas de Python con `TODO` y el revisor |
| `cuadernos/` | Cuadernos de Colab de los capítulos 1, 2, 4 y 5 |

## Verla en tu computadora

Requiere Node 22.12 o superior.

    npm install
    npm run dev

## Publicarla

1. Sube la carpeta a un repositorio **público** llamado `ml-con-las-manos`. Colab solo puede abrir los cuadernos si es público.
2. En Vercel: **Add New > Project**, importa el repositorio y pulsa **Deploy**. Detecta Astro solo.

Si usas otro nombre o usuario, cámbialo en `src/config.ts` y en la primera celda de cada archivo de `cuadernos/`.

## Si cambias el taller

`public/ml-taller.zip` es una copia de `taller/`. Vuelve a crearla así:

    rm public/ml-taller.zip
    cp -r taller /tmp/ml-taller && (cd /tmp && zip -r - ml-taller) > public/ml-taller.zip

El progreso se guarda en el navegador (`localStorage`). No hay servidor ni base de datos.

Designed by Alejandro Pari - Maxl
