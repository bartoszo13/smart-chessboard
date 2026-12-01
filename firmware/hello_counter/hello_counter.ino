// Counter that proves the whole chain works: compile -> upload -> run -> serial output.

unsigned long counter = 0;

void setup() {
  Serial.begin(115200);      // serial port at 115200 bps
  delay(500);
  Serial.println("ESP32-S3 start");
}

void loop() {
  Serial.print("ESP32-S3 dziala, licznik = ");
  Serial.println(counter);
  counter++;
  delay(1000);
}