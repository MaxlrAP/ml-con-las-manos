#pragma once
#include <math.h>
#include "modelo.h"
const int VENTANA = 200, PASO = 50, CANALES = 2;

// Devuelve la posición del gesto ganador en CLASES
int clasificar(const float s[VENTANA][CANALES]) {
  float x[N_CARACT] = {0};
  for (int c = 0; c < CANALES; c++) {
    float media = 0, mav = 0, rms = 0, wl = 0;
    int zc = 0;
    // TODO 1: Calcula media, mav, rms, wl y zc del canal c, igual que en emg.py
    x[c] = mav;
    x[CANALES + c] = rms;
    x[2 * CANALES + c] = wl;
    x[3 * CANALES + c] = zc;
  }
  int mejor = 0;
  // TODO 2: Para cada clase k: puntaje = B[k] + suma de W[k][j] * x[j]. Gana el mayor
  return mejor;
}
