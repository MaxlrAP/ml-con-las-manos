#include <ESP32Servo.h>
#include "clasificador.h"              // y modelo.h, en esta misma carpeta

const int PINES[CANALES] = {34, 35}, PIN_SERVO = 18;
const uint32_t PERIODO_US = 1000;
const int N_VOTOS = 5;                 // decide con las últimas 5 ventanas

float ventana[VENTANA][CANALES];
int llenas = 0, votos[N_VOTOS], iVoto = 0, actual = -1;
uint32_t siguiente;
Servo servo;

void mover(int clase) {
  String g = CLASES[clase];
  if (g == "puno") servo.write(150);   // cierra la mano
  if (g == "abrir") servo.write(20);   // abre la mano
  if (g == "pellizco") servo.write(90);
}                                      // en reposo mantiene la posición

void setup() {
  Serial.begin(921600);
  analogReadResolution(12);
  servo.attach(PIN_SERVO);
  for (int i = 0; i < N_VOTOS; i++) votos[i] = -1;
  siguiente = micros();
}

void loop() {
  if ((int32_t)(micros() - siguiente) < 0) return;
  siguiente += PERIODO_US;
  for (int c = 0; c < CANALES; c++) ventana[llenas][c] = analogRead(PINES[c]);
  if (++llenas < VENTANA) return;

  votos[iVoto] = clasificar(ventana);
  iVoto = (iVoto + 1) % N_VOTOS;
  int cuenta[N_CLASES] = {0};
  for (int i = 0; i < N_VOTOS; i++) if (votos[i] >= 0) cuenta[votos[i]]++;
  for (int k = 0; k < N_CLASES; k++)
    if (cuenta[k] > N_VOTOS / 2 && k != actual) {   // mayoría clara
      actual = k;
      Serial.println(CLASES[k]);
      mover(k);
    }
  // conserva los últimos 150 ms y espera 50 ms de datos nuevos
  memmove(ventana, ventana[PASO], sizeof(float) * (VENTANA - PASO) * CANALES);
  llenas = VENTANA - PASO;
}
