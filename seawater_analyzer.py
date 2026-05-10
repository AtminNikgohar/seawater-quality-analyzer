import matplotlib.pyplot as plt
import numpy as np

def analyze_temperature(temp):
    if temp < 0:
        status = "dangerous"
        reason = "too cold for most marine life"
        score = 0
    elif temp <= 15:
        status = "warning"
        reason = "cold, only cold-water species thrive"
        score = 50
    elif temp <= 30:
        status = "healthy"
        reason = "optimal range for marine life"
        score = 100
    elif temp <= 35:
        status = "warning"
        reason = "warm, coral bleaching risk"
        score = 40
    else:
        status = "dangerous"
        reason = "too hot, lethal for most species"
        score = 0
    return status, reason, score

def analyze_ph(ph):
    if ph < 7.5:
        status = "dangerous"
        reason = "highly acidic, dissolves shells"
        score = 0
    elif ph <= 7.9:
        status = "warning"
        reason = "slightly acidic, harms coral"
        score = 50
    elif ph <= 8.3:
        status = "healthy"
        reason = "optimal pH for marine life"
        score = 100
    elif ph <= 8.5:
        status = "warning"
        reason = "slightly alkaline, stresses fish"
        score = 40
    else:
        status = "dangerous"
        reason = "too alkaline, toxic for most species"
        score = 0
    return status, reason, score

def analyze_salinity(salinity):
    if salinity < 30:
        status = "dangerous"
        reason = "too fresh, osmotic stress on marine life"
        score = 0
    elif salinity <= 33:
        status = "warning"
        reason = "slightly low, affects osmoregulation"
        score = 50
    elif salinity <= 37:
        status = "healthy"
        reason = "optimal salinity for ocean species"
        score = 100
    elif salinity <= 40:
        status = "warning"
        reason = "slightly high, stresses most species"
        score = 40
    else:
        status = "dangerous"
        reason = "too salty, lethal for most marine life"
        score = 0
    return status, reason, score

def analyze_oxygen(oxygen):
    if oxygen < 2:
        status = "dangerous"
        reason = "hypoxic, most marine life cannot survive"
        score = 0
    elif oxygen <= 4:
        status = "warning"
        reason = "low oxygen, only tolerant species survive"
        score = 50
    elif oxygen <= 8:
        status = "healthy"
        reason = "optimal oxygen level for marine life"
        score = 100
    elif oxygen <= 10:
        status = "warning"
        reason = "slightly high, can indicate algae bloom"
        score = 60
    else:
        status = "dangerous"
        reason = "supersaturated, gas bubble disease risk"
        score = 20
    return status, reason, score

def plot_results(temp, ph, salinity, oxygen, location="Unknown"):
    parameters = ["Temperature", "pH", "Salinity", "Oxygen"]

    scores = [
        analyze_temperature(temp)[2],
        analyze_ph(ph)[2],
        analyze_salinity(salinity)[2],
        analyze_oxygen(oxygen)[2],
    ]

    colors = []
    for score in scores:
        if score >= 80:
            colors.append("#1D9E75")
        elif score >= 40:
            colors.append("#EF9F27")
        else:
            colors.append("#E24B4A")

    plt.figure(figsize=(10, 5))
    bars = plt.bar(parameters, scores, color=colors, edgecolor="white", linewidth=0.5)

    for bar, score in zip(bars, scores):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
                f"{score}/100", ha="center", va="bottom", fontsize=11, fontweight="bold")

    plt.axhline(80, color="#1D9E75", linestyle="--", linewidth=1, label="Healthy threshold (80)")
    plt.axhline(40, color="#E24B4A", linestyle="--", linewidth=1, label="Danger threshold (40)")
    plt.ylim(0, 115)
    plt.title(f"Seawater Quality Scores — {location}")
    plt.ylabel("Health Score (0-100)")
    plt.legend()
    plt.tight_layout()
    plt.show()

def generate_report(temp, ph, salinity, oxygen, location="Unknown"):
    print(f"\n{'='*55}")
    print(f"  Seawater Quality Report — {location}")
    print(f"{'='*55}")

    parameters = {
        "Temperature (°C)": analyze_temperature(temp),
        "pH Level":         analyze_ph(ph),
        "Salinity (ppt)":   analyze_salinity(salinity),
        "Dissolved Oxygen": analyze_oxygen(oxygen),
    }

    scores = []
    for param, (status, reason, score) in parameters.items():
        scores.append(score)
        if status == "healthy":
            indicator = "✓"
        elif status == "warning":
            indicator = "!"
        else:
            indicator = "✗"
        print(f"\n  {indicator} {param}")
        print(f"    Status  : {status.upper()}")
        print(f"    Reason  : {reason}")
        print(f"    Score   : {score}/100")

    overall_score = sum(scores) / len(scores)
    print(f"\n{'='*55}")
    print(f"  Overall Health Score : {overall_score:.1f}/100")

    if overall_score >= 80:
        print(f"  Verdict : EXCELLENT — safe for all marine life")
    elif overall_score >= 60:
        print(f"  Verdict : GOOD — safe for most marine life")
    elif overall_score >= 40:
        print(f"  Verdict : POOR — only hardy species survive")
    else:
        print(f"  Verdict : CRITICAL — dangerous for marine life")
    print(f"{'='*55}\n")

def get_user_input():
    print("\n" + "="*55)
    print("  Seawater Quality Analyzer")
    print("="*55)

    location = input("\n  Enter location name: ")

    print("\n  Enter the following water readings:")
    temp     = float(input("  Temperature (°C)       : "))
    ph       = float(input("  pH Level (0-14)        : "))
    salinity = float(input("  Salinity (ppt)         : "))
    oxygen   = float(input("  Dissolved Oxygen (mg/L): "))

    return location, temp, ph, salinity, oxygen

location, temp, ph, salinity, oxygen = get_user_input()
generate_report(temp, ph, salinity, oxygen, location)
plot_results(temp, ph, salinity, oxygen, location)