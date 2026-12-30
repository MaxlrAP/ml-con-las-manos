// Capítulo 6. Envía "lecturaA,lecturaB" 1000 veces por segundo.
const int PIN_A = 34, PIN_B = 35;      // ADC1: funciona aunque uses Wi-Fi
const uint32_t PERIODO_US = 1000;
uint32_t siguiente;

void setup() {
  Serial.begin(921600);
  analogReadResolution(12);            // lecturas de 0 a 4095
  siguiente = micros();
}

void loop() {
  // TODO 1: Sin delay(): cuando micros() alcance a "siguiente", súmale el período y envía ambas lecturas
}
