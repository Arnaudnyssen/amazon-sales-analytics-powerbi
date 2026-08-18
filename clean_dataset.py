import re
import pandas as pd
import numpy as np


def clean_amazon_dataset(input_csv_path, output_csv_path, output_excel_path=None):
    """
    Nettoie le dataset Amazon brut et produit un fichier CSV + Excel exploitables sous Power BI.

    Étapes :
      1. Nettoyage des titres (strip, fillna)
      2. Parsing de la note client (Regex "X out of 5 stars" -> float)
      3. Parsing du nombre d'avis (suppression des caractères non numériques)
      4. Parsing de la vélocité de vente mensuelle (k+ -> x1000)
      5. Normalisation des prix courant et catalogue
      6. Calcul des métriques financières (remise, CA mensuel estimé)
      7. Création des flags booléens (Best Seller, Sponsored, Couponed)
      8. Flags de risque opérationnel (quality_risk_flag, high_demand_flag)
      9. Parsing de la date de collecte
     10. Filtrage final et export

    Args:
        input_csv_path   : Chemin vers le CSV brut (non nettoyé)
        output_csv_path  : Chemin de sortie pour le CSV nettoyé
        output_excel_path: (Optionnel) Chemin de sortie pour l'export Excel Power BI

    Returns:
        DataFrame nettoyé
    """
    print(f"[1/10] Lecture du fichier brut : {input_csv_path}")
    df = pd.read_csv(input_csv_path, low_memory=False)
    initial_count = len(df)
    print(f"       {initial_count:,} lignes chargées.")

    # ─── Étape 1 : Nettoyage des Titres ────────────────────────────────────────
    df['Title'] = df['Title'].fillna('').astype(str).str.strip()
    print(f"[2/10] Titres nettoyés.")

    # ─── Étape 2 : Parsing de la Note Client ────────────────────────────────────
    def parse_rating(val):
        """Extrait la valeur numérique d'une note type '4.6 out of 5 stars'."""
        if pd.isna(val):
            return np.nan
        match = re.search(r'([0-9\.]+)\s*out of', str(val))
        if match:
            try:
                return float(match.group(1))
            except ValueError:
                pass
        try:
            return float(val)
        except ValueError:
            return np.nan

    df['clean_rating'] = df['Rating'].apply(parse_rating)
    print(f"[3/10] Notes parsees (clean_rating). "
          f"Valeurs valides : {df['clean_rating'].notna().sum():,}")

    # ─── Étape 3 : Parsing du Nombre d'Avis ────────────────────────────────────
    def parse_int(val):
        """Extrait uniquement les chiffres d'une chaîne (ex: '3,750' -> 3750)."""
        if pd.isna(val):
            return 0
        cleaned = re.sub(r'[^\d]', '', str(val))
        return int(cleaned) if cleaned else 0

    df['clean_review_count'] = df['Number_of_reviews'].apply(parse_int)
    print(f"[4/10] Avis parses (clean_review_count). "
          f"Total avis : {df['clean_review_count'].sum():,}")

    # ─── Étape 4 : Vélocité de Vente Mensuelle ──────────────────────────────────
    def parse_bought_last_month(val):
        """
        Convertit '300+ bought in past month' -> 300
        et '10k+ bought in past month' -> 10000
        """
        if pd.isna(val):
            return 0
        s = str(val).lower()
        # Cas "10k+" ou "1k+"
        match_k = re.search(r'(\d+)\s*k\+', s)
        if match_k:
            return int(match_k.group(1)) * 1000
        # Cas "300+"
        match_num = re.search(r'(\d+)\+?', s)
        if match_num:
            return int(match_num.group(1))
        return 0

    df['clean_units_bought_last_month'] = df['bought_in_last_month'].apply(parse_bought_last_month)
    print(f"[5/10] Velocite parsee (clean_units_bought_last_month). "
          f"Total unités/mois : {df['clean_units_bought_last_month'].sum():,}")

    # ─── Étape 5 : Normalisation des Prix ──────────────────────────────────────
    def parse_price(val):
        """Supprime les symboles monétaires et convertit en float."""
        if pd.isna(val):
            return np.nan
        cleaned = re.sub(r'[^\d\.]', '', str(val))
        try:
            return float(cleaned)
        except ValueError:
            return np.nan

    df['clean_current_price'] = df['Current/discounted_price'].apply(parse_price)
    df['clean_listed_price'] = df['Listed_price'].apply(parse_price)

    # Règle de cohérence tarifaire
    # a) Si prix catalogue manquant → fallback sur prix courant
    df['clean_listed_price'] = df['clean_listed_price'].fillna(df['clean_current_price'])
    # b) Prix catalogue ne peut pas être inférieur au prix courant (remisé)
    df['clean_listed_price'] = np.where(
        df['clean_listed_price'] < df['clean_current_price'],
        df['clean_current_price'],
        df['clean_listed_price']
    )
    print(f"[6/10] Prix normalises (clean_current_price & clean_listed_price).")

    # ─── Étape 6 : Métriques Financières ────────────────────────────────────────
    df['discount_amount'] = np.maximum(0, df['clean_listed_price'] - df['clean_current_price']).round(2)
    df['discount_pct'] = np.where(
        df['clean_listed_price'] > 0,
        (df['discount_amount'] / df['clean_listed_price']) * 100,
        0
    ).round(2)

    df['est_monthly_revenue'] = (
        df['clean_units_bought_last_month'] * df['clean_current_price']
    ).round(2)

    print(f"[7/10] Metriques financieres calculees.")
    print(f"       CA mensuel estimé total : ${df['est_monthly_revenue'].sum():,.0f}")

    # ─── Étape 7 : Badges Booléens ──────────────────────────────────────────────
    df['is_best_seller_bool'] = (
        df['is_best_seller'].astype(str).str.lower().str.contains('best seller', na=False)
    )
    df['is_sponsored_bool'] = (
        df['is_sponsored'].astype(str).str.lower().str.contains('sponsored', na=False)
    )
    # Note : 'is_couponed_bool' peut capturer large — à affiner si nécessaire
    df['is_couponed_bool'] = (
        df['is_couponed'].astype(str).str.lower().str.contains('coupon|save', na=False)
    )
    print(f"[8/10] Badges booleens crees "
          f"(Best Seller: {df['is_best_seller_bool'].sum():,} | "
          f"Sponsored: {df['is_sponsored_bool'].sum():,}).")

    # ─── Étape 8 : Flags de Risque Opérationnel ─────────────────────────────────
    # quality_risk_flag : note < 3.5 étoiles ET vélocité >= 50 unités/mois
    #   → produits à fort risque de retours massifs et coût SAV élevé
    df['quality_risk_flag'] = (
        (df['clean_rating'] < 3.5) &
        (df['clean_units_bought_last_month'] >= 50)
    )

    # high_demand_flag : >= 500 unités achetées par mois
    #   → produits à forte vélocité (priorités de stock & Blue Ocean)
    df['high_demand_flag'] = df['clean_units_bought_last_month'] >= 500

    print(f"[9/10] Flags operationnels crees "
          f"(Quality Risk: {df['quality_risk_flag'].sum():,} | "
          f"High Demand: {df['high_demand_flag'].sum():,}).")

    # ─── Étape 9 : Parsing de la Date de Collecte ───────────────────────────────
    df['clean_collected_at'] = pd.to_datetime(
        df['collected_at'], errors='coerce', dayfirst=True
    )

    # ─── Étape 10 : Sélection des Colonnes & Export ─────────────────────────────
    clean_cols = [
        'Title',
        'clean_rating',
        'clean_review_count',
        'clean_units_bought_last_month',
        'clean_current_price',
        'clean_listed_price',
        'discount_amount',
        'discount_pct',
        'est_monthly_revenue',
        'is_best_seller_bool',
        'is_sponsored_bool',
        'is_couponed_bool',
        'quality_risk_flag',
        'high_demand_flag',
        'buy_box_availability',
        'delivery_details',
        'sustainability_badges',
        'clean_collected_at',
        'product_url',
        'image_url',
    ]

    # Garder uniquement les colonnes qui existent dans le DataFrame
    existing_cols = [c for c in clean_cols if c in df.columns]
    missing_cols = [c for c in clean_cols if c not in df.columns]
    if missing_cols:
        print(f"       [!] Colonnes absentes du CSV source (ignorees) : {missing_cols}")

    clean_df = df[existing_cols].copy()

    # Filtre final : on ne garde que les lignes avec un prix valide
    before_filter = len(clean_df)
    clean_df = clean_df.dropna(subset=['clean_current_price'])
    dropped = before_filter - len(clean_df)

    # Dédoublonnage sur le titre unique du produit
    before_dedup = len(clean_df)
    clean_df = clean_df.drop_duplicates(subset=['Title'], keep='first')
    dedup_dropped = before_dedup - len(clean_df)

    print(f"[10/10] Nettoyage et dedoublonnage termines.")
    print(f"        Lignes initiales            : {initial_count:,}")
    print(f"        Lignes sans prix supprimees : {dropped:,}")
    print(f"        Doublons de titres suppr.   : {dedup_dropped:,}")
    print(f"        Produits uniques conserves : {len(clean_df):,}")

    # Export CSV
    clean_df.to_csv(output_csv_path, index=False)
    print(f"\n[OK] CSV propre sauvegarde : {output_csv_path}")

    # Export Excel (optionnel)
    if output_excel_path:
        clean_df.to_excel(output_excel_path, index=False, engine='openpyxl')
        print(f"[OK] Excel sauvegarde      : {output_excel_path}")

    return clean_df


if __name__ == "__main__":
    # Lancer directement ce fichier pour tester le pipeline de nettoyage seul
    input_file = r"C:\Users\utente\Downloads\archive (1)\amazon_sales_data_uncleaned.csv"
    output_csv = r"c:\Users\utente\Projet Amazon\amazon_sales_cleaned.csv"
    output_excel = r"c:\Users\utente\Projet Amazon\resultat.xlsx"
    clean_amazon_dataset(input_file, output_csv, output_excel)
