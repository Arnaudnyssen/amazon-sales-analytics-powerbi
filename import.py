import os
import pandas as pd
from clean_dataset import clean_amazon_dataset

# ─── Chemins des fichiers ────────────────────────────────────────────────────
# Chemin vers le fichier brut (à adapter si votre archive est ailleurs)
INPUT_CSV = r"C:\Users\utente\Downloads\archive (1)\amazon_sales_data_uncleaned.csv"

# Répertoire courant (même dossier que ce script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_CSV   = os.path.join(BASE_DIR, "amazon_sales_cleaned.csv")
OUTPUT_EXCEL = os.path.join(BASE_DIR, "resultat.xlsx")

# ─── Vérification de l'existence du fichier source ──────────────────────────
if not os.path.exists(INPUT_CSV):
    raise FileNotFoundError(
        f"\n❌ Fichier source introuvable : {INPUT_CSV}\n"
        "   Vérifiez que le CSV brut Amazon est bien à cet emplacement."
    )

# ─── Lancement du pipeline de nettoyage ─────────────────────────────────────
print("=" * 60)
print(" AMAZON SALES DATA PIPELINE — Démarrage")
print("=" * 60)

df_cleaned = clean_amazon_dataset(INPUT_CSV, OUTPUT_CSV, OUTPUT_EXCEL)

# ─── Résumé final ────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print(" PIPELINE TERMINE - Resume")
print("=" * 60)
print(f"  Produits propres   : {len(df_cleaned):,}")
print(f"  CA mensuel estime  : ${df_cleaned['est_monthly_revenue'].sum():,.0f}")
print(f"  Note moyenne       : {df_cleaned['clean_rating'].mean():.2f} / 5.0")
print(f"  Remise moyenne     : {df_cleaned['discount_pct'].mean():.1f}%")
print(f"\n  Fichiers generes :")
print(f"    -> {OUTPUT_CSV}")
print(f"    -> {OUTPUT_EXCEL}")
print("=" * 60)
print("\n[OK] Pret pour l'import dans Power BI ! Ouvrez 'resultat.xlsx'.")