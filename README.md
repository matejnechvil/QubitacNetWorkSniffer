# QubitacNetworkSniffer

Nástroj pro zachytávání, monitorování a analýzu síťového provozu. Umožňuje sledovat komunikaci zařízení, zaznamenávat informace o síťových paketech a odhalovat podezřelé chování či anomálie v síti. Později bude součástí projektu Qubitac.

**Verze:** 0.1.0 (vývoj, není produkčně použitelné)

## 1. Cíle projektu

- Získávání IP adres, portů, protokolů a DNS dotazů.
- Seskupování paketů do jednotlivých komunikací (flows).
- Ukládání informací do PostgreSQL.
- Detekce podezřelých intervalů komunikace a dalších anomálií.
- Zjišťování přibližné geografické polohy IP adres.
- Poskytování dat přes lokální REST API.
- Příprava na propojení s Avalonia UI projektu Qubitac.

## 2. Aktuální stav

| Oblast | Stav |
|---|---|
| Zachytávání paketů (Scapy) | ✅ hotovo |
| Parsování IPv4, TCP/UDP | ✅ hotovo |
| Parsování IPv6, ICMP, DNS | ❌ chybí |
| Časové značky paketů | 🐞 chyba: `timestamp` se nenastavuje, `start_time`/`end_time` jsou `NULL` |
| Seskupování do flows (5-tuple) | 🟡 funguje, ale neukládá směr komunikace |
| Ukládání do PostgreSQL | 🟡 základní funkce (`save_flow`, `get_flows`, `get_flow`) |
| Průběžné ukládání bez blokování zachytávání | ❌ zatím se ukládá až po skončení zachytávání |
| Konfigurace (`config.py`) | ❌ prázdný soubor |
| Analýza a detekce anomálií (`analyzer.py`) | ❌ prázdný soubor |
| GeoIP | ❌ není implementováno |
| REST API (`api.py`) | ❌ prázdný soubor |
| Testy | ❌ chybí |

## 3. Struktura projektu

| Soubor | Odpovědnost | Stav |
|---|---|---|
| `main.py` | Spuštění a propojení všech modulů | ✅ |
| `config.py` | Konfigurace snifferu a nastavení | ❌ prázdný |
| `capture.py` | Zachytávání paketů pomocí Scapy | ✅ |
| `packet_parser.py` | Extrakce informací z paketů | ✅ (základ) |
| `flows.py` | Seskupování paketů a počítání statistik | 🟡 |
| `analyzer.py` | Analýza provozu a detekce anomálií | ❌ prázdný |
| `database.py` | Práce s PostgreSQL databází | 🟡 |
| `api.py` | REST API pro externí aplikace | ❌ prázdný |
| `requirements.txt` | Seznam potřebných knihoven | ✅ (bez verzí) |
| `.env` | Přihlašovací údaje k databázi (necommitovat) | ✅ |
| `.env.example` | Vzor `.env` bez hesel | plánováno |
| `tests/` | Testy parseru a flows | plánováno |

## 4. Průběh zpracování

Cílový stav:

1. `capture.py` zachytává pakety z vlastního PC nebo sítě (hub, port mirroring, gateway apod.).
2. `packet_parser.py` převede paket na strukturovaná data.
3. `flows.py` přiřadí paket k odpovídající komunikaci.
4. `analyzer.py` vyhodnotí případné anomálie.
5. `database.py` uloží výsledky do PostgreSQL.
6. `api.py` umožní ostatním aplikacím získat uložené informace.

Dnešní stav: běží kroky 1, 2, 3 a 5. Zachytává se pevně 5 sekund, pakety se drží v paměti a flows se po skončení zachytávání uloží do databáze jedním během.

## 5. Požadavky a spuštění

- Python 3.9 nebo novější
- PostgreSQL
- Windows: Npcap. Linux: práva roota nebo `CAP_NET_RAW`. Zachytávání paketů vyžaduje zvýšená oprávnění.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Vytvořte soubor `.env` v kořeni projektu:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=qubitac
DB_USER=postgres
DB_PASSWORD=vase_heslo
```

Spuštění (jako administrátor / root):

```bash
python main.py
```

Databázi a tabulku `flows` program vytvoří sám při startu.

## 6. Plán vývoje

### Fáze 1 – Základní zachytávání
- [x] Nainstalovat Scapy a Npcap.
- [x] Implementovat `capture.py`.
- [x] Implementovat `packet_parser.py`.
- [x] Vypisovat zachycené pakety do konzole.
- [ ] Opravit časové značky paketů.
- [ ] Parsovat DNS dotazy, IPv6 a ICMP.

### Fáze 2 – Databáze a komunikace
- [x] Vytvořit databázi (PostgreSQL místo původně plánovaného SQLite).
- [x] Ukládat informace o zachycené komunikaci.
- [x] Implementovat `flows.py`.
- [x] Zaznamenávat počty paketů a bajtů.
- [ ] Zaznamenávat časové údaje (závisí na opravě timestampu).
- [ ] Ukládat směr komunikace (kdo spojení inicioval).
- [ ] Průběžná agregace flows s timeoutem a dávkový zápis do DB (fronta a samostatné vlákno).
- [ ] Indexy a tabulky `dns_queries` a `alerts`.

### Fáze 3 – Analýza
- [ ] Implementovat detekci pravidelných intervalů komunikace.
- [ ] Detekovat neobvyklé množství provozu.
- [ ] Přidat GeoIP (databáze GeoLite2).
- [ ] Ukládat upozornění do databáze.

### Fáze 4 – API
- [ ] Implementovat FastAPI.
- [ ] Endpoint pro historii komunikace.
- [ ] Endpoint pro statistiky.
- [ ] Endpoint pro upozornění.
- [ ] Připravit rozhraní pro Avalonia UI.

### Průřezově
- [ ] `config.py` a `.env.example`
- [ ] Testy (`pytest`) a pinnuté verze v `requirements.txt`
- [ ] `logging` místo `print`

## 7. Zásady projektu

- Každý soubor má jednu hlavní odpovědnost.
- Moduly by měly být co nejméně závislé na sobě.
- Zachytávání paketů nesmí blokovat ukládání do databáze (zatím nesplněno).
- Neuchovávat zbytečně kompletní obsah všech paketů.
- API bude ve výchozím nastavení dostupné pouze lokálně (`127.0.0.1`).
- Projekt bude možné později provozovat na Raspberry Pi.
- Přihlašovací údaje patří do `.env`, který se nikdy necommituje.
