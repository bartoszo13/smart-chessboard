# Dziennik pomiarów

Sprzęt i środowisko (stan na 01.12.2026):
- płytka: Waveshare ESP32-S3-DEV-KIT-N8R8-M (24243), w Arduino IDE jako "ESP32S3 Dev Module"
- środowisko i wersja: Arduino IDE 2, pakiet esp32 (Espressif) 3.3.12
- ustawienia płytki: Flash 8MB (64Mb), PSRAM OPI, Partition Scheme 8M with spiffs, USB CDC On Boot Disabled, Upload Mode UART0 / Hardware CDC, CPU 240 MHz
- port: COM4 (CH343), Serial 115200
- kabel USB-C z żyłami danych (30AWG/2C + 24AWG/2C)

---

## 01.12.2026 – uruchomienie płytki (hello_counter)

**Cel:** sprawdzić, czy cały łańcuch działa: kompilacja, wgranie, uruchomienie i odbiór danych na komputerze.

**Co zostało zrobione:** program wypisujący co sekundę licznik na porcie szeregowym.  

**Wyniki:**
- przed pierwszą linią kilka śmieciowych znaków (dane złapane przy otwieraniu portu (np. komunikaty startowe) - nie błąd)
- linie z aktualnym wynikiem przychodzą co 1s
- po RST licznik wraca i ponownie zaczyna liczenie od 0

**Wnioski:** środowisko i połączenie z płytką działa.

---

## 01.12.2026 – test wbudowanego ADC (adc_test)

**Cel:** sprawdzić, czy ADC działa i jaki ma zakres.

**Podłączenie:** jeden przewód F-F z pinu IO1 do GND, potem do 3V3, potem odłączony.

**Wyniki:**
| Połączenie | raw | mV |
|---|---|---|
| IO1 → GND | 0 | 0 |
| IO1 → 3V3 | 4095 | 3134 |
| przewód odłączony | losowe | losowe |

**Wnioski:** 
- przy 3V3 ADC dobija do końca skali (4095 dla 12 bitów), a 3134 mV to górna granica zakresu (ok. 3,1 V, a nie rzeczywiste 3,3 V).
- czujnik bez pola daje ok. 1,65 V, czyli środek zakresu (ma zapas w obie strony)
- niepodłączone łapie zakłócenia dając losowe dane, więc każde wejście analogowe musi być do czegoś podłączone

--- 
## 01.12.2026 – uśrednianie odczytów ADC (adc_avg)

**Cel:** dostać jedną wartość na punkt pomiarowy i odchylenie standardowe mierzące szum (w formacie CSV).

**Ustawienia:** 50 próbek na pomiar w formacie `t_ms,pin,n,raw_mean,mv_mean,mv_std`, `delay(1)` między próbkami, std liczone z sumy i sumy kwadratów, wynik co ok. 550 ms (500ms przerwy + 50 * 1ms).

**Wyniki – GND:**
```
17617,1,50,0.00,0.00,0.00
18167,1,50,0.00,0.00,0.00
18717,1,50,0.00,0.00,0.00
19267,1,50,0.00,0.00,0.00
```

**Wyniki – 3V3:**
```
45117,1,50,4095.00,3134.00,0.00
45667,1,50,4095.00,3134.00,0.00
46217,1,50,4095.00,3134.00,0.00
46767,1,50,4095.00,3134.00,0.00
```

**Wyniki – odłączony:**
```
144667,1,50,1331.62,1069.92,1085.24
145217,1,50,1581.74,1265.96,1140.26
145767,1,50,1394.40,1113.88,1119.33
146317,1,50,1588.02,1270.04,1144.06
```

**Wyniki:**
| Sytuacja | mv_mean | mv_std |
|---|---|---|
| IO1 do GND | 0 | 0 |
| IO1 do 3V3 | 3134 (nasycenie) | 0 |
| odłączony | 1049–1740 | 1050–1165 |

**Wnioski:**
- dalej: porównać wbudowany ADC z ADS1115 w takich samych warunkach dla obu

--- 
## 02.12.2026 – eksport uśrednionych odczytów ADC (serial_logger.py)

**Cel:** zapisywanie linii CSV z uśrednionymi danymi odczytów ADC do pliku na komputerze.

**Co zostało zrobione:** program walidujący poprawność dekodowanej linii i zapisujący odczyty w pliku (z opcją ustawienia etykiety, portu i czasu nasłuchiwania przez argparse)

**Wyniki:** (w plikach testowych `2026-12-02_211213_test_IO1_GND.csv`, `2026-12-02_211236_test_IO1_3V3.csv`):
- IO1 do GND: 10 zapisanych / 0 pominiętych, 0 mV (pojedynczy szum do 0,10 mV),
- IO1 do 3V3: 10 / 0, 4095 / 3134 mV, std 0.

**Poprawka po przeglądzie kodu:** ESP32 nadaje bez przerwy, więc pierwsza linia po otwarciu portu może być ucięta (dodano `reset_input_buffer()` i odrzucenie pierwszej przeczytanej linii)

**Wnioski:**
- przed uruchomieniem skryptu zamknąć Serial Monitor,
- porty sprawdzać przez `python -m serial.tools.list_ports -v`