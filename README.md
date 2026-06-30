# Dziennik 29 — klucze i podpowiedzi

Prosta, statyczna strona do gry książkowej **Dziennik 29**. Zagadki rozwiązujesz
w książce, a tutaj wpisujesz odpowiedź — w nagrodę dostajesz **hasło kodowe**.
Jeśli utkniesz, możesz po kolei odkrywać podpowiedzi (z potwierdzeniem).

To pojedynczy plik `index.html` — bez zależności, bez budowania.

## Uruchomienie lokalne

Najprościej — otwórz `index.html` w przeglądarce (działa z `file://`).

Albo serwer dostępny w sieci lokalnej (np. dla telefonu):

```bash
python3 serve.py          # http://localhost:8000  oraz  http://<twoje-ip>:8000
python3 serve.py 9000     # inny port
```

## GitHub Pages

Strona działa na GitHub Pages bez żadnej konfiguracji — routing odbywa się
przez hash (`#/0`, `#/1`, …), więc wystarczy statyczny hosting plików.
Włącz Pages w *Settings → Pages → Branch: `main` / root*.

## Co jest czym

- `index.html` — cała aplikacja (UI + wbudowane dane: odpowiedzi, hasła, podpowiedzi)
- `serve.py` — lokalny serwer dla sieci LAN
