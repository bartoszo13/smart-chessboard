// Averages N ADC readings on GPIO1 and prints a single CSV line per measurement.

const int ADC_PIN = 1;
const int N = 50;

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("t_ms,pin,n,raw_mean,mv_mean,mv_std");
}

void loop() {
  float sumRaw = 0;
  float sumMv = 0;
  float sumMvSq = 0;

  for (int i = 0; i < N; i++) {
    int raw = analogRead(ADC_PIN);
    int mv = analogReadMilliVolts(ADC_PIN);

    sumRaw += raw;
    sumMv += mv;
    sumMvSq += mv * mv;

    delay(1);
  }

  float rawMean = sumRaw / N;
  float mvMean = sumMv / N;

  float variance = sumMvSq / N - mvMean * mvMean;
  if (variance < 0) {
    variance = 0;
  }
  float mvStd = sqrt(variance);

  Serial.print(millis());
  Serial.print(",");
  Serial.print(ADC_PIN);
  Serial.print(",");
  Serial.print(N);
  Serial.print(",");
  Serial.print(rawMean, 2);
  Serial.print(",");
  Serial.print(mvMean, 2);
  Serial.print(",");
  Serial.println(mvStd, 2);

  delay(500);
}
