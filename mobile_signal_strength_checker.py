# College Mobile Signal Checker 📱📡

print("📡 College Mobile Signal Checker")
print("--------------------------------")

signal = int(input("Enter mobile signal strength (0-100): "))

if signal >= 70:
    print("🟢 Strong signal")
    print("📱 Mobile network is working well.")
elif signal >= 40:
    print("🟡 Medium signal")
    print("📶 Network may be slow sometimes.")
else:
    print("🔴 Weak signal")
    print("⚠️ Mobile signal is poor in this area.")
    print("📍 Try moving to an open area or near a window.")
