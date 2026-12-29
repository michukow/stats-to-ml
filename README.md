# Od statystyki do ML

Moja ścieżka nauki od klasycznej ekonometrii do podstaw uczenia maszynowego. Każdą metodę najpierw wyprowadzam ręcznie (na tablecie), a potem implementuję od zera w NumPy i sprawdzam z profesjonalnymi bibliotekami (`statsmodels`, `scipy`).

Równolegle buduję narzędzia do **oceny jakości i wartości danych**: moduły A–E.

**Stan (29.12.2026, 72 dni nauki):** fazy 1–5 zamknięte, moduły A, B i D gotowe, projekt „Ruch rowerowy w Krakowie a pogoda” zakończony. Następne: faza 6 (wstęp do ML).

## Najważniejsze projekty

### Audytor jakości danych (aplikacja Streamlit)
**Wersja online:** [audytor-danych.streamlit.app](https://audytor-danych.streamlit.app/)

`Audyt/app.py`: wgrywasz dowolny plik CSV, a aplikacja sama wykrywa:
- braki danych,
- zduplikowane wiersze,
- wartości ujemne w kolumnach liczbowych,
- outliery (reguła k·IQR, próg ustawiany suwakiem),
- niespójny zapis kategorii (wielkość liter, spacje),
- daty z przyszłości.

Na testowym zbiorze rolniczym (`Audyt/generuj_dane.py`) z celowo wprowadzonymi wadami audytor wykrywa wszystkie 6 rodzajów wad. Te same kontrole zrobione w SQL przez DuckDB (`Audyt/audyt_sql.py`) dają identyczne wyniki.

Uruchomienie lokalne:
```
cd Audyt
python -m streamlit run app.py
```

### Funkcja konsumpcji USA: dlaczego R² = 0,998 kłamało
Własna tabelka regresji (`regresja.py`: współczynniki, błędy standardowe, t, p, R²), zgodna ze `statsmodels` co do ostatniej cyfry, na kwartalnych danych makro USA 1959–2009.

| Model | R² | Durbin–Watson | Elastyczność konsumpcji | Stopa procentowa |
|---|---|---|---|---|
| Poziomy | 0,998 | 0,24 | 1,03 | „istotna” (p = 0,006) |
| Różnice | 0,20 | 1,89 | 0,34 [0,24; 0,43] | nieistotna (p = 0,24) |

W modelu w poziomach reszty są silnie autokorelowane (DW = 0,24), więc błędy standardowe są zaniżone, a istotność pozorna. Model w różnicach usuwa problem i pokazuje, że konsumpcja reaguje na kwartalny wzrost dochodu tylko w około 1/3, czyli ludzie wygładzają wydatki.

### Ruch rowerowy w Krakowie a pogoda
Folder [`rowery-kraków/`](rowery-kraków/), szczegóły w osobnym README. Prawie 10 lat dziennych pomiarów z liczników rowerowych [ZTP Kraków](https://ztp.krakow.pl/rower/pomiary-ruchu-rowerowego/dane-tabelaryczne) połączonych z pogodą z ZTP i Open-Meteo.

**Wynik:** Bulwary to trasa „pogodowa”, Mogilska to trasa „kalendarzowa”.

| Czynnik (model log, SE Newey–West) | Bulwary (rekreacja) | Mogilska (dojazdy) |
|---|---|---|
| temperatura, +1°C | **+12,4%** | +8,2% |
| opady, +1 mm | **−4,8%** | −3,2% |
| sobota / niedziela (vs poniedziałek) | −13,8% / −1,7% | **−46,9% / −47,6%** |

Po drodze: audyt danych (jedna spacja zamieniła kolumnę z 3000 pomiarów w tekst), porównanie dwóch źródeł pogody (temperatura r = 0,995, opady r = 0,63), model liniowy, diagnostyka (DW = 1,36, test White'a p ≈ 10⁻⁷⁴, prognozy ujemne zimą) i przejście na model logarytmiczny.

### Moduł D: wykrywacz danych osobowych
Folder `Wykrywacz/`. Skaner, który sprawdza, czy zbiór danych zawiera dane osobowe. Zasada: **regex szuka szeroko, reguła sprawdza dokładnie**.

| Typ danych | Jak wykrywany | Plik |
|---|---|---|
| PESEL | 11 cyfr + suma kontrolna (wagi 1-3-7-9-…, mod 10) | `pesel.py` |
| NIP | 3 formaty zapisu (`1234567890`, `123-456-78-90`, `123-45-67-890`) + suma kontrolna (wagi 6-5-7-2-3-4-5-6-7, mod 11) | `nip.py` |
| telefon | 9 cyfr w różnych zapisach, opcjonalnie `+48`; lookaround `(?<!\d)…(?!\d)` nie pozwala wyciąć numeru ze środka PESEL-u czy NIP-u | `kontakty.py` |
| e-mail | `nazwa@domena.końcówka` | `kontakty.py` |

**Skaner CSV** (`skaner.py`) przechodzi plik wiersz po wierszu i liczy dane osobowe w każdej kolumnie. Test na 500 fikcyjnych zamówieniach firmy rolniczej (wszystkie numery zmyślone):

| Kolumna | Znalezione | Prawda |
|---|---|---|
| `nip_klienta` – NIP | 354 | 354 |
| `kontakt` – telefony / e-maile | 228 / 211 | 228 / 211 |
| `uwagi` – telefony / e-maile | 67 / 64 | 67 / 64 |
| `uwagi` – PESEL | **71** | **65** |

**Najciekawszy wynik: suma kontrolna nie daje pewności.** 6 nadmiarowych „PESEL-i” to numery zamówień, które przypadkiem spełniają sumę kontrolną. W czystej kolumnie `nr_zamowienia` test przechodzi **57 z 500** losowych numerów, czyli ok. 11%, bo cyfra kontrolna ma tylko 10 możliwych wartości. Wnioski dla raportu:
- wyniki dzielę na **pewniejsze** (PESEL, NIP: suma kontrolna) i **możliwe** (telefony, e-maile: tylko wzorzec, do ręcznej weryfikacji),
- **odsetek trafień w kolumnie mówi więcej niż pojedyncze trafienie**: ok. 10% to losowe numery, blisko 100% to prawdziwe PESEL-e.

## Faza 1: Metoda najmniejszych kwadratów
- Wyprowadzenie MNK z minimalizacji sumy kwadratów reszt, własności $\sum e_i = 0$ i $\sum x_i e_i = 0$.
- Zapis macierzowy $b = (X^TX)^{-1}X^Ty$, R² i skorygowane R².
- Symulacja Monte Carlo rozkładu $b_1$ (`monte_carlo.py`): rozrzut rośnie proporcjonalnie do σ i maleje jak $1/\sqrt{n}$.

![Histogram oszacowań b1](histogram.png)

## Faza 2: Zmienne losowe ciągłe
Gęstość $f(x) = x^2/9$ na $[0, 3]$:
- całkowanie numeryczne metodą punktu środkowego (`całka.py`), błąd maleje jak $1/N^2$,
- mediana metodą bisekcji: 22 iteracje dla tolerancji $10^{-6}$,
- losowanie metodą odwracania dystrybuanty (`mediana_rozklad.py`),
- wartość oczekiwana 2,25 i wariancja 0,3375, sprawdzone całką i próbą.

![Histogram próby i gęstość](histogram_gestosc.png)

## Faza 3: Wnioskowanie
- Nieobciążoność $b_1$ i wzór $SE(b_1) = \sigma / \sqrt{\sum (x_i - \bar x)^2}$, zweryfikowane symulacją (teoria 0,1255, Monte Carlo 0,1259).
- Test t i p-value (`test_t.py`), symulacja znaczenia p-value.
- Przedziały ufności.
- Test F (`test_F.py`): model konsumpcji istotny łącznie (F = 24,6), stopa procentowa sama nie (F = 1,37 = t²).

### Moduł A: audyt próbkowy
Jak oszacować odsetek wadliwych rekordów w dużym zbiorze bez sprawdzania wszystkich:
- przedział ufności dla odsetka (`Audyt/audyt_probkowy.py`),
- symulacja trafności: przedział „95%” trafia w 94,5% przypadków przy n = 400, ale tylko w 77,5% przy n = 50, bo w małej próbie często nie ma ani jednej wady,
- kalkulator wielkości próby (`Audyt/wielkosc_proby.py`): ±0,5 pp przy 4% wad wymaga 5901 rekordów.

## Faza 4: Diagnostyka
Każdy problem pokazany symulacją, w której znam prawdziwe parametry:

| Problem | Co się psuje | Wynik symulacji | Plik |
|---|---|---|---|
| Autokorelacja | SE zaniżone | DW = 0,24 w modelu konsumpcji, 1,89 po przejściu na różnice | `autokorelacja.py` |
| Heteroskedastyczność | SE zaniżone | prawdziwy rozrzut b₁ = 0,191, wzór daje 0,150 (−21%) | `heteroskedastycznosc.py` |
| ↳ naprawa: odporne SE White'a | | 0,181 (−5%) | `odporne_se.py` |
| ↳ wykrywanie: test White'a od zera | | LM = 19,96, p = 4,6·10⁻⁵, zgodne z `het_white` ze statsmodels | `test_white.py` |
| Współliniowość | SE zawyżone √VIF razy | VIF = 63 → rozrzut b₁ rośnie ok. 6 razy | `wspolliniowosc.py` |
| Zmienne pominięte | b obciążone | b₁ = 3,26 zamiast 2,00; wzór β₁ + β₂·δ przewiduje 3,256 | `zmienne_pominiete.py` |

Wniosek z fazy: autokorelacja, heteroskedastyczność i współliniowość psują **pewność** wyników (SE, t, p), ale nie same oszacowania. Zmienne pominięte psują **same oszacowania** i tego nie naprawią żadne odporne błędy standardowe.

## Faza 5: Szeregi czasowe
Wszystko na kwartalnych danych makro USA (`macrodata` ze statsmodels) albo na symulacjach, w których znam prawdę.

| Temat | Pytanie | Wynik |
|---|---|---|
| Regresja pozorna | Jak często test t „widzi” związek między dwoma niezależnymi szeregami? | biały szum: **5,2%** (tyle, ile powinien), błądzenie losowe: **74,8%** (n = 100) |
| Stacjonarność, test ADF | Które szeregi mają pierwiastek jednostkowy? | konsumpcja niestacjonarna, dochód i stopa stacjonarne (kod napisany samodzielnie) |
| ARIMA(1,1,0) | Czy model przewidziałby kryzys 2007–09? | rzeczywiste wartości mieszczą się w przedziale 95% prognozy |
| Stabilność, CUSUM | Czy współczynniki zmieniają się w czasie? | statystyka nie przekracza granic, lekki dryf od ok. 1969 r. |
| Prognoza Monte Carlo (`fan.py`) | Jak niepewna jest prognoza konsumpcji na 3 lata? | mediana **ok. +10%**, pas P10–P90 ok. +6% do +15% |

### Prognoza Monte Carlo: wykres wachlarzowy
Model AR(1) dla kwartalnego wzrostu log-konsumpcji: $g_t = c + \varphi\, g_{t-1} + e_t$, oszacowany własnym MNK ($c = 0{,}0059$, $\varphi = 0{,}296$). Zamiast zakładać rozkład normalny, losuję błędy ze zwracaniem z prawdziwych reszt (bootstrap):
- 10 000 ścieżek na 12 kwartałów, w pełni zwektoryzowane (`rng.choice`, `cumsum(axis=1)`),
- sprawdzenie: średni wzrost z symulacji 0,00830, teoria $c/(1-\varphi) = 0{,}00832$,
- pasy P10/P50/P90 z `np.percentile(axis=0)`, które rozszerzają się z każdym kwartałem, bo niepewność się kumuluje.

**Wniosek:** przy $\varphi \approx 0{,}3$ model ma krótką pamięć. Po spadku z 2009 r. prognoza od razu wraca do normalnego tempa wzrostu, a prawdziwe ożywienie było wolniejsze. To ograniczenie prostego AR(1), nie błąd w kodzie.

**Złapany błąd:** licznik pętli `for phi in range(H)` nadpisał współczynnik $\varphi$, który na koniec pętli miał wartość 11. Przy $\varphi > 1$ proces jest niestacjonarny i prognoza eksplodowała do ~700 000 (w logarytmach!).

## Plan

- [x] **Faza 1:** MNK: wyprowadzenie, zapis macierzowy, R², implementacja
- [x] **Faza 2:** zmienne ciągłe: gęstość, całkowanie numeryczne, mediana, wariancja, losowanie z rozkładu
- [x] **Faza 3:** wnioskowanie: SE, test t, przedziały ufności, test F
  - [x] **Moduł A: audyt próbkowy**
- [x] **Faza 4:** diagnostyka: autokorelacja, heteroskedastyczność, współliniowość, zmienne pominięte
  - [x] **Moduł B: audytor jakości danych** (pandas + Streamlit, wdrożony online, wersja SQL w DuckDB)
  - [ ] **Moduł C: wycena danych regresją.** Regresja hedoniczna ceny zbioru od jego cech
- [x] **Projekt: ruch rowerowy w Krakowie a pogoda**
- [x] **Moduł D: wykrywanie danych osobowych** (PESEL, NIP, telefony, e-maile, skaner CSV)
  - [ ] rozszerzenie: test „10% czy 100%” dla kolumn i zakładka w aplikacji audytora
- [x] **Faza 5:** szeregi czasowe: regresja pozorna, stacjonarność, ADF, ARIMA, CUSUM, bootstrap reszt, prognozy Monte Carlo
- [ ] **Faza 6:** wstęp do ML: funkcja straty, gradient descent, Ridge i Lasso, walidacja krzyżowa
  - [ ] **Moduł E: wartość danych dla modelu.** Krzywe uczenia, model z danym zbiorem i bez niego
- [ ] **Tor równoległy:** SQL (DuckDB), R jako kontrola wyników


## Wymagania

```
pip install numpy pandas scipy matplotlib statsmodels streamlit duckdb requests
```