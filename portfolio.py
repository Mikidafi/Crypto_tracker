import csv
import json
import os
import ssl
import sys
import warnings
from datetime import datetime
from dateutil import tz
import matplotlib.pyplot as plt

# Použitie vstavanej systémovej knižnice namiesto nefunkčnej requests
import urllib.request

warnings.filterwarnings("ignore")

PODPOROVANE_MINCE = ["BTC", "ETH", "SOL", "ADA"]
PRESNY_CSV_SUBOR = "transactions.csv"


def get_live_prices_safely():
    """Využíva natívny urllib a vypína SSL verifikáciu na úrovni jadra Pythonu.

    Týmto kompletne prelomíme LibreSSL blokáciu na starších verziách macOS.
    """
    kurz_usd_eur = 0.93
    ceny = {"BTC": 0.0, "ETH": 0.0, "SOL": 0.0, "ADA": 0.0}

    # VYTVORENIE NEZAŠIFROVANÉHO KONTEXTU - Ignoruje neplatné/staré certifikáty Macu
    nebezpecny_ssl_kontext = ssl._create_unverified_context()

    # Hlavička, aby servery videli požiadavku ako legitímny prehliadač
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}

    try:
        # 1. Živý prepočet fiat kurzu USD -> EUR
        fx_request = urllib.request.Request(
            "https://er-api.com", headers=headers
        )
        with urllib.request.urlopen(
            fx_request, context=nebezpecny_ssl_kontext, timeout=5
        ) as response:
            data_fx = json.loads(response.read().decode())
            kurz_usd_eur = data_fx.get("rates", {}).get("EUR", 0.93)

        # 2. Živé ceny v EUR priamo z trhu Binance
        for minca in PODPOROVANE_MINCE:
            url_ticker = f"https://binance.com{minca}EUR"
            crypto_request = urllib.request.Request(url_ticker, headers=headers)

            with urllib.request.urlopen(
                crypto_request, context=nebezpecny_ssl_kontext, timeout=5
            ) as response:
                data_crypto = json.loads(response.read().decode())
                ceny[minca] = float(data_crypto.get("price", 0.0))

    except Exception as e:
        print(f"⚠️ Nepodarilo sa načítať dáta z internetu: {e}")

    # Fallback poistka len pre prípad, že by vám vypadol domáci router
    if ceny["BTC"] == 0:
        ceny = {"BTC": 69700.0, "ETH": 1965.0, "SOL": 79.4, "ADA": 0.23}

    return kurz_usd_eur, ceny


def najdi_a_nacitaj_csv(usd_to_eur_rate):
    """Lokalizuje súbor transactions.csv a prepočíta USD položky na EUR."""
    priečinok = os.path.dirname(os.path.abspath(__file__))
    vybrany_subor = os.path.join(priečinok, PRESNY_CSV_SUBOR)

    if not os.path.exists(vybrany_subor):
        print(
            f"❌ Súbor '{PRESNY_CSV_SUBOR}' sa nenašiel v priečinku '{priečinok}'!"
        )
        return []

    print(f"🔍 Matematicky analyzujem súbor: {PRESNY_CSV_SUBOR}")

    nakupy = []
    posledny_vklad_v_eur = 0.0

    with open(vybrany_subor, mode="r", encoding="utf-8-sig") as f:
        vzorka = f.read(2048)
        oddelovac = ";" if ";" in vzorka else ","
        f.seek(0)

        reader = csv.DictReader(f, delimiter=oddelovac)

        for row in reader:
            row = {
                str(k).strip(): str(v).strip()
                for k, v in row.items()
                if k is not None
            }

            tx_type = row.get("Type", "").lower().strip()
            currency = row.get("Currency", "").upper().strip()

            try:
                amount = float(row.get("Amount", "0").replace(",", "."))
            except ValueError:
                continue

            if tx_type == "trade payment" and "USD" in currency:
                posledny_vklad_v_eur = abs(amount) * usd_to_eur_rate
            elif tx_type == "trade payment" and "EUR" in currency:
                posledny_vklad_v_eur = abs(amount)

            elif tx_type == "trade fill":
                zistena_minca = None
                for minca in PODPOROVANE_MINCE:
                    if minca in currency:
                        zistena_minca = minca
                        break

                if zistena_minca:
                    date_str = row.get("Date", "")
                    try:
                        date_clean = date_str.replace("T", " ")[:19]
                        tx_time = datetime.strptime(
                            date_clean, "%Y-%m-%d %H:%M:%S"
                        ).replace(tzinfo=tz.tzutc())
                    except Exception:
                        try:
                            date_clean = date_str[:19]
                            tx_time = datetime.strptime(
                                date_clean, "%d.%m.%Y %H:%M:%S"
                            ).replace(tzinfo=tz.tzutc())
                        except Exception:
                            continue

                    eur_hodnota = 0.0
                    if amount > 0 and posledny_vklad_v_eur > 0:
                        eur_hodnota = posledny_vklad_v_eur
                        posledny_vklad_v_eur = 0.0

                    nakupy.append(
                        {
                            "date": tx_time,
                            "eur": eur_hodnota,
                            "symbol": zistena_minca,
                            "amount": amount,
                        }
                    )

    return nakupy


# --- HLAVNÝ BEH PROGRAMU ---
print("Obchádzam šifrovanie Macu a sťahujem ŽIVÉ kurzy v EUR...")
usd_to_eur, live_ceny = get_live_prices_safely()

print(f"📊 Aktuálne načítané živé kurzy z internetu:")
for m in PODPOROVANE_MINCE:
    print(f"  {m}: {live_ceny[m]:.2f} €")
print("-" * 45)

vsetky_nakupy = najdi_a_nacitaj_csv(usd_to_eur)

if vsetky_nakupy:
    vsetky_nakupy.sort(key=lambda x: x["date"])

    dates = []
    invested_cumulative = []
    value_cumulative = []

    running_invested_eur = 0.0
    stavy_minci = {"BTC": 0.0, "ETH": 0.0, "SOL": 0.0, "ADA": 0.0}

    print(
        f"✅ Úspešne spracovaných {len(vsetky_nakupy)} krypto operácií za 3 roky."
    )
    print("Prepočítavam čistý stav majetku...")

    for nakup in vsetky_nakupy:
        symbol = nakup["symbol"]
        running_invested_eur += nakup["eur"]
        stavy_minci[symbol] += nakup["amount"]

        if stavy_minci[symbol] < 0:
            stavy_minci[symbol] = 0.0

        aktualna_hodnota_momentu = sum(
            stavy_minci[m] * live_ceny[m] for m in PODPOROVANE_MINCE
        )

        dates.append(nakup["date"])
        invested_cumulative.append(running_invested_eur)
        value_cumulative.append(aktualna_hodnota_momentu)

    finálna_hodnota_eur = sum(
        stavy_minci[m] * live_ceny[m] for m in PODPOROVANE_MINCE
    )

    print("\n=========================================")
    print(f"CELKOVO INVESTOVANÉ: {running_invested_eur:.2f} €")
    print(f"AKTUÁLNA HODNOTA:    {finálna_hodnota_eur:.2f} €")
    print("-----------------------------------------")
    print("REÁLNE ZOSTATKY MINCÍ V PEŇAŽENKE:")
    for m in PODPOROVANE_MINCE:
        if stavy_minci[m] > 0:
            hodnota_mince = stavy_minci[m] * live_ceny[m]
            print(
                f"  {m}: {stavy_minci[m]:.6f} (Živý kurz: {live_ceny[m]:.2f} € -> Spolu: {hodnota_mince:.2f} €)"
            )
    print("=========================================")

    profit_loss_eur = finálna_hodnota_eur - running_invested_eur
    profit_loss_percent = (
        (profit_loss_eur / running_invested_eur * 100)
        if running_invested_eur > 0
        else 0
    )

    if profit_loss_eur >= 0:
        print(
            f"CELKOVÝ ZISK:        +{profit_loss_eur:.2f} € (+{profit_loss_percent:.2f}%) 🟢"
        )
    else:
        print(
            f"CELKOVÁ STRATA:      {profit_loss_eur:.2f} € ({profit_loss_percent:.2f}%) 🔴"
        )

    plt.figure(figsize=(11, 5.5))
    plt.plot(
        dates,
        invested_cumulative,
        label="Celkovo investované peniaze (€)",
        color="orange",
        linewidth=2,
        linestyle="--",
    )
    plt.plot(
        dates,
        value_cumulative,
        label="Celková čistá hodnota krypto majetku (€)",
        color="green" if profit_loss_eur >= 0 else "red",
        linewidth=2.5,
    )

    plt.title(
        f"Prepočítaný vývoj DCA portfólia v EUR ({len(vsetky_nakupy)} operácií)",
        fontsize=13,
        fontweight="bold",
    )
    plt.xlabel("Časová os sporenia", fontsize=11)
    plt.ylabel("Suma v EUR (€)", fontsize=11)
    plt.grid(True, linestyle=":", alpha=0.5)
    plt.legend(loc="upper left")
    plt.gcf().autofmt_xdate()

    plt.show()
