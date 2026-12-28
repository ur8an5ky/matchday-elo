# Matchday Elo

Aplikacja do prognozowania meczów piłkarskich na podstawie rankingu Elo, działająca na Google Cloud. Projekt na przedmiot „Podstawy tworzenia aplikacji z wykorzystaniem usług Google Cloud”.

- Każda drużyna ma ranking Elo, który zmienia się po każdym meczu.
- Na podstawie różnicy rankingów aplikacja prognozuje wyniki kolejnej kolejki.
- Przycisk „Rozegraj kolejkę” odtwarza prawdziwe wyniki z zakończonego sezonu, a ranking przelicza się na oczach użytkownika.
- Całe środowisko jest stawiane i usuwane przy użyciu Terraforma.

## Plan projektu

### 1. Ranking Elo lokalnie

Cel: działający i przetestowany model, zanim cokolwiek trafi do chmury.

- Wczytanie wyników Premier League 2024/25 (380 meczów, dane [openfootball](https://github.com/openfootball/football.json), licencja CC0)
- Obliczanie oczekiwanego wyniku meczu i nowych rankingów obu drużyn
- Prognoza liczona zawsze przed aktualizacją rankingu
- Symulacja całego sezonu, kolejka po kolejce
- Testy jednostkowe obliczeń

### 2. Infrastruktura na Google Cloud

- Cloud Run: strona z API oraz osobny procesor kolejek
- Pub/Sub: przekazywanie kolejek do przeliczenia
- Firestore: rankingi, mecze i prognozy
- Terraform: postawienie i usunięcie całego środowiska
- Diagram architektury: model C4, poziom 2

### 3. Aplikacja i monitoring

- Strona z tabelą Elo, zmianami punktów i prognozami
- Przyciski „Rozegraj kolejkę” i „Reset”
- Własne logi aplikacji, np. przeliczona kolejka lub pominięty duplikat
- Własna metryka, np. liczba przeliczonych meczów
- Scenariusz demo na prezentację