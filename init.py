import os
import fastf1
import pandas as pd

# 1. Crear carpetas de trabajo
os.makedirs("lnd", exist_ok=True)
os.makedirs("cache_folder", exist_ok=True)
fastf1.Cache.configure(cache_dir="cache_folder")

sessions_to_load = ["FP1", "FP2", "FP3", "Q", "R"]

sessions_info_list = []
all_drivers_list = []
all_laps_list = []
all_telemetry_list = []

print("Iniciando descarga del fin de semana completo...")

for s_name in sessions_to_load:
  try:
    print(f"-> Procesando sesión {s_name}...")
    session = fastf1.get_session(2026, "Spa-Francorchamps", s_name)
    session.load(telemetry=True, weather=False, messages=False)

    # A. Información de la sesión (para races.csv / sessions.csv)
    info_dict = session.session_info.copy()
    info_dict["SessionType"] = s_name
    info_dict["SessionKey"] = f"2026_Spa_{s_name}"
    sessions_info_list.append(info_dict)

    # B. Catálogo de pilotos por sesión (incluye pilotos reserva en FP1)
    drivers_df = pd.DataFrame(session.results)
    drivers_df["SessionType"] = s_name
    drivers_df["SessionKey"] = f"2026_Spa_{s_name}"
    all_drivers_list.append(drivers_df)

    # C. Tiempos de vuelta (laps)
    laps_df = session.laps.copy()
    laps_df["SessionType"] = s_name
    laps_df["SessionKey"] = f"2026_Spa_{s_name}"
    all_laps_list.append(laps_df)

    # D. Telemetría masiva
    for driver in session.drivers:
      try:
        drv_laps = session.laps.pick_drivers(driver)
        drv_tel = drv_laps.get_telemetry().copy()
        drv_tel["Driver"] = driver
        drv_tel["SessionType"] = s_name
        drv_tel["SessionKey"] = f"2026_Spa_{s_name}"
        all_telemetry_list.append(drv_tel)
      except Exception as e:
        print(f"   [!] Sin telemetría para piloto {driver} en {s_name}: {e}")

  except Exception as err:
    print(f"Error cargando la sesión {s_name}: {err}")

# 2. Consolidad y guardar en lnd
print("\nExportando datos consolidados a 'lnd/'...")

# Metadata de sesiones -> races.csv
df_races_full = pd.DataFrame(sessions_info_list)
df_races_full.to_csv("lnd/races.csv", index=False)

# Pilotos -> drivers.json
df_drivers_full = pd.concat(all_drivers_list, ignore_index=True)
df_drivers_full.to_json("lnd/drivers.json", orient="records")

# Vueltas -> laps.csv
df_laps_full = pd.concat(all_laps_list, ignore_index=True)
df_laps_full.to_csv("lnd/laps.csv", index=False)

# Telemetría -> telemetry_full_race.json
df_tel_full = pd.concat(all_telemetry_list, ignore_index=True)
df_tel_full.to_json("lnd/telemetry_full_race.json", orient="records")

print(
    f"¡Completado! Total de registros de telemetría:"
    f" {len(df_tel_full):,}".replace(",", ".")
)