"// ================================================================
//  Carrito simple con reporte continuo:
//
//  IR D0 -> D7
//  - IR = 0 (blanco) -> motores AVANZAN, Arduino manda "0"
//  - IR = 1 (negro)  -> motores SE DETIENEN, Arduino manda "1"
//
//  L298N:
//    ENA -> D5, ENB -> D6
//    IN1 -> D8, IN2 -> D9, IN3 -> D10, IN4 -> D11
//
//  UART con Raspberry Pico W por Level Shifter:
//    Arduino D3 (TX) -> LevelShifter HV -> LV -> Pico GP1 (RX)
//    Pico GP0 (TX)   -> LevelShifter LV -> HV -> Arduino D2 (RX) [no usado ahora]
// ================================================================

#include <SoftwareSerial.h>

// UART hacia Pico (SoftwareSerial en D2=RX, D3=TX)
SoftwareSerial picoSerial(2, 3);  // RX=D2, TX=D3

// ---- Pines driver L298N ----
const int ENA = 5, ENB = 6;    // PWM
const int IN1 = 8, IN2 = 9;    // Motor A
const int IN3 = 10, IN4 = 11;  // Motor B

// ---- Sensor IR ----
const int IR_PIN = 7;              // D0 del IR
const int IR_DETECT_STATE = HIGH;  // 1 = negro (como mediste)

// ---- Velocidad ----
const int SPEED_PWM = 150;  // 0..255 (ajusta según tu carrito)

// ---- Prototipos ----
void setDirForward();
void advanceAt(int pwm);
void stopAll();

void setup() {
  // Motores
  pinMode(ENA, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);

  // Sensor
  pinMode(IR_PIN, INPUT);

  // Serial PC y UART Pico
  Serial.begin(9600);
  picoSerial.begin(9600);

  // Estado inicial
  stopAll();
  setDirForward();  // fija dirección "adelante"

  Serial.println("ARDUINO_LISTO");
  picoSerial.println("ARDUINO_LISTO");
}

void loop() {
  int ir = digitalRead(IR_PIN);  // 0 = blanco, 1 = negro

  if (ir == IR_DETECT_STATE) {
    // NEGRO -> se DETIENE, envía "1"
    stopAll();
    Serial.println("1");
    picoSerial.println("1");
  } else {
    // BLANCO -> AVANZA, envía "0"
    setDirForward();
    advanceAt(SPEED_PWM);
    Serial.println("0");
    picoSerial.println("0");
  }

  // Cada ~200 ms reporta el estado (ajusta si quieres más lento/rápido)
  delay(200);
}

// ===================== FUNCIONES =====================

void setDirForward() {
  // Ambos motores adelante
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
}

void advanceAt(int pwm) {
  if (pwm < 0) pwm = 0;
  if (pwm > 255) pwm = 255;
  analogWrite(ENA, pwm);
  analogWrite(ENB, pwm);
}

void stopAll() {
  analogWrite(ENA, 0);
  analogWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}
" CODIGO DE ARDUINO