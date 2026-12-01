// Built-in ADC test on GPIO1: GND -> 0, 3V3 -> 4095 (ADC ceiling).

const int ADC_PIN = 1;   // GPIO1, ADC1

void setup() {
  Serial.begin(115200);
}

void loop() {
  int raw = analogRead(ADC_PIN);
  int mv = analogReadMilliVolts(ADC_PIN);

  Serial.print("raw = ");
  Serial.print(raw);
  Serial.print(", mV = ");
  Serial.println(mv);

  delay(200);
}
