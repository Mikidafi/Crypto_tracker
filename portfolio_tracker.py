import csv
import os
import sys
import warnings
from datetime import datetime

# Umlčanie varovaní na Macu
warnings.filterwarnings("ignore")

import matplotlib.animation as animation
import matplotlib.pyplot as plt

PODPOROVANE_MINCE = ["BTC", "ETH", "SOL", "ADA"]
ANYCOIN_CSV = "transactions.csv"
COINMATE_CSV = "coinmate_export.csv"


def ziskaj_zive_ceny_od_pouzivatela():
    """Načíta presne tie čísla, ktoré ste zadali do okien na ploche."""
    ceny = {}
    kurz_usd_eur = 0.92

    if len(sys.argv) >= 5:
        try:
            ceny["BTC"] = float(sys.argv[1].replace(",", "."))
            ceny["ETH"] = float(sys.argv[2].replace(",", "."))
            ceny["SOL"] = float(sys.argv[3].replace(",", "."))
            ceny["ADA"] = float(sys.argv[4].replace(",", "."))
            return kurz_usd_eur, ceny
        except ValueError:
            pass

    print("\n==================================================")
    print("      ZADAJTE AKTUÁLNE TRHOVÉ CENY V EURÁCH       ")
    print("==================================================")
    try:
        ceny["BTC"] = float(input("👉 Zadajte kurz BTC (€): ").replace(",", "."))
        ceny["ETH"] = float(input("👉 Zadajte kurz ETH (€): ").replace(",", "."))
        ceny["SOL"] = float(input("👉 Zadajte kurz SOL (€): ").replace(",", "."))
        ceny["ADA"] = float(input("👉 Zadajte kurz ADA (€): ").replace(",", "."))
    except ValueError:
        print("\n❌ Chyba: Neplatné čísla!")
        sys.exit()

    return kurz_usd_eur, ceny


def nacitaj_anycoin(usd_to_eur_rate):
    priečinok = os.path.dirname(os.path.abspath(__file__))
    vybrany_subor = os.path.join(priečinok, ANYCOIN_CSV)
    if not os.path.exists(vybrany_subor):
        return []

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
                        )
                    except Exception:
                        try:
                            date_clean = date_str[:19]
                            tx_time = datetime.strptime(
                                date_clean, "%d.%m.%Y %H:%M:%S"
                            )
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


def nacitaj_coinmate():
    priečinok = os.path.dirname(os.path.abspath(__file__))
    vybrany_subor = os.path.join(priečinok, COINMATE_CSV)
    if not os.path.exists(vybrany_subor):
        return []

    nakupy = []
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
            tx_type = row.get("Type", "").upper().strip()
            market = row.get("Market", "").upper().strip()

            if "BUY" not in tx_type and "SELL" not in tx_type:
                continue

            zistena_minca = None
            for minca in PODPOROVANE_MINCE:
                if market.startswith(minca):
                    zistena_minca = minca
                    break

            if not zistena_minca:
                continue

            try:
                coin_amount = float(row.get("Amount", "0").replace(",", "."))
                eur_spent = float(row.get("Total", "0").replace(",", "."))

                if "SELL" in tx_type:
                    coin_amount = -abs(coin_amount)
                    eur_spent = 0.0

                date_str = row.get("Date", "")
                try:
                    date_clean = date_str.replace("T", " ")[:19]
                    tx_time = datetime.strptime(
                        date_clean, "%d.%m.%Y %H:%M:%S"
                    )
                except Exception:
                    try:
                        tx_time = datetime.strptime(
                            date_clean, "%Y-%m-%d %H:%M:%S"
                        )
                    except Exception:
                        continue

                if abs(coin_amount) > 0:
                    nakupy.append(
                        {
                            "date": tx_time,
                            "eur": eur_spent,
                            "symbol": zistena_minca,
                            "amount": coin_amount,
                        }
                    )
            except ValueError:
                continue
    return nakupy


# --- HLAVNÝ BEH ---
usd_to_eur, vami_zadane_ceny = ziskaj_zive_ceny_od_pouzivatela()

print("🔍 Načítavam a zlučujem históriu z oboch zmenární...")
vsetky_nakupy = nacitaj_anycoin(usd_to_eur) + nacitaj_coinmate()

if not vsetky_nakupy:
    print("\n❌ Nenašli sa žiadne transakcie.")
else:
    vsetky_nakupy.sort(key=lambda x: x["date"])

    dates = []
    invested_cumulative = []
    value_cumulative = []

    running_invested_eur = 0.0
    stavy_minci = {"BTC": 0.0, "ETH": 0.0, "SOL": 0.0, "ADA": 0.0}

    for nakup in vsetky_nakupy:
        symbol = nakup["symbol"]
        running_invested_eur += nakup["eur"]
        stavy_minci[symbol] += nakup["amount"]

        if stavy_minci[symbol] < 0:
            stavy_minci[symbol] = 0.0

        aktualna_hodnota = sum(
            stavy_minci[m] * vami_zadane_ceny[m] for m in PODPOROVANE_MINCE
        )

        dates.append(nakup["date"])
        invested_cumulative.append(running_invested_eur)
        value_cumulative.append(aktualna_hodnota)

    now = datetime.now()
    dates.append(now)
    invested_cumulative.append(running_invested_eur)

    finálna_hodnota_eur = sum(
        stavy_minci[m] * vami_zadane_ceny[m] for m in PODPOROVANE_MINCE
    )
    value_cumulative.append(finálna_hodnota_eur)

    profit_loss_eur = finálna_hodnota_eur - running_invested_eur
    profit_loss_percent = (
        (profit_loss_eur / running_invested_eur * 100)
        if running_invested_eur > 0
        else 0
    )
    p_sign = "+" if profit_loss_eur >= 0 else ""

    text_info = (
        f"==================================================\n"
        f" CELKOVO INVESTOVANÉ:  {running_invested_eur:,.2f} €\n"
        f" AKTUÁLNA HODNOTA:     {finálna_hodnota_eur:,.2f} €\n"
        f" CELKOVÝ VÝSLEDOK:     {p_sign}{profit_loss_eur:,.2f} € ({p_sign}{profit_loss_percent:.2f}%)\n"
        f"==================================================\n"
        f" SKUTOČNÉ DRŽANÉ MNOŽSTVO V PEŇAŽENKE:\n"
    )
    for m in PODPOROVANE_MINCE:
        if stavy_minci[m] > 0:
            hodnota_mince = stavy_minci[m] * vami_zadane_ceny[m]
            text_info += f"  • {m}: {stavy_minci[m]:.6f}   (Trhová hodnota dnes: {hodnota_mince:,.2f} €)\n"
    text_info += f"=================================================="

    print("\n" + text_info)

    # === ŽIVÁ ANIMÁCIA GRAFU ===
    # ZMENENÉ: Upravený pomer height_ratios na [2.5, 1.5] pre posunutie tabuľky vyššie
    fig, (ax, ax_text) = plt.subplots(
        2, 1, figsize=(11, 8.5), gridspec_kw={"height_ratios": [2.5, 1.5]}
    )

    ax.set_title(
        f"Plynulý vývoj DCA portfólia ({len(vsetky_nakupy)} operácií - Anycoin & Coinmate)",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_xlabel("Časová os sporenia (3 roky)", fontsize=10)
    ax.set_ylabel("Suma v EUR (€)", fontsize=10)
    ax.grid(True, linestyle=":", alpha=0.5)

    line_invested, = ax.plot(
        [],
        [],
        label="Celkovo investované (€)",
        color="orange",
        linewidth=2,
        linestyle="--",
    )
    line_value, = ax.plot(
        [],
        [],
        label="Čistá hodnota portfólia (€)",
        color="green" if profit_loss_eur >= 0 else "red",
        linewidth=2.5,
    )
    ax.legend(loc="upper left")

    ax.set_xlim(min(dates), max(dates))
    ax.set_ylim(0, max(max(value_cumulative), max(invested_cumulative)) * 1.1)
    fig.autofmt_xdate()

    ax_text.axis("off")
    # ZMENENÉ: Vertikálne posunutie y=0.98 namiesto 0.95 pre lepšie zarovnanie pod graf
    t_obj = ax_text.text(
        0.02,
        0.98,
        "",
        transform=ax_text.transAxes,
        fontsize=11,
        fontfamily="monospace",
        verticalalignment="top",
        bbox=dict(
            boxstyle="round,pad=0.5", facecolor='#f7f9fa', edgecolor='#cfd8dc'
        ),
    )

    krok = max(1, len(dates) // 150)

    def init():
        line_invested.set_data([], [])
        line_value.set_data([], [])
        t_obj.set_text("")
        return line_invested, line_value, t_obj

    def update(frame):
        idx = min(frame * krok, len(dates))
        line_invested.set_data(dates[:idx], invested_cumulative[:idx])
        line_value.set_data(dates[:idx], value_cumulative[:idx])

        if idx >= len(dates):
            t_obj.set_text(text_info)
        return line_invested, line_value, t_obj

    pocet_snimkov = (len(dates) // krok) + 2
    # ZMENENÉ: interval=8 namiesto 20 pre 3-krát rýchlejšiu a plynulejšiu animáciu
    ani = animation.FuncAnimation(
        fig,
        update,
        frames=pocet_snimkov,
        init_func=init,
        blit=False,
        interval=2,
        repeat=False,
    )

    plt.tight_layout()
    plt.show()
