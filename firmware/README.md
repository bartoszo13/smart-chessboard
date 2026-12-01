# firmware

ESP32-S3 code for the chessboard. Built with Arduino IDE 2.

Board: Waveshare ESP32-S3-DEV-KIT-N8R8-M, core: esp32 by Espressif 3.3.12.

In Tools I use "ESP32S3 Dev Module" with:
- USB CDC On Boot: Disabled (serial goes through the CH343 chip, COM4 on my PC)
- Flash Size: 8MB, Partition Scheme: 8M with spiffs
- PSRAM: OPI PSRAM
- everything else default

Serial monitor runs at 115200.

Things to remember:
- analog inputs only on ADC1 (GPIO1-10), ADC2 doesn't play well with WiFi
- GPIO35-37 are taken by PSRAM
- if upload fails, hold BOOT, tap RST, let go of BOOT and try again

hello_counter/ - just prints a counter every second, used it to check the setup works
adc_test/ - prints analogRead and analogReadMilliVolts from GPIO1, tested on GND (0) and 3V3 (4095 / 3134 mV, that's the ADC ceiling)
adc_avg/ - averages 50 readings on GPIO1, prints CSV (t_ms,pin,n,raw_mean,mv_mean,mv_std)