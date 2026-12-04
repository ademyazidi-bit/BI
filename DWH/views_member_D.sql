/*
  MEMBRE D - TACHE 1
  Vues SQL pour le dashboard Power BI
  Base : bi_marketing
  Schema source : dwh

  IMPORTANT :
  - Les ventes sont des depenses agregees par client et categorie.
  - Le dataset ne contient pas de ventes avant/apres campagne ni de montants de remise.
  - La vue produit presente donc une analyse des depenses par categorie,
    et non une elasticite-prix reelle.
*/

-- 1) PERFORMANCE DES CAMPAGNES
-- Conversion = clients ayant accepte / clients presents dans la campagne.
-- Le denominateur est le nombre de lignes clients de la campagne (normalement 2240).
CREATE OR REPLACE VIEW dwh.vw_campaign_performance AS
SELECT
    p."PromotionKey",
    p."PromotionCode",
    p."PromotionName",
    COUNT(*) AS total_customers,
    SUM(CASE WHEN e."Accepted" = 1 THEN 1 ELSE 0 END) AS accepted_customers,
    SUM(CASE WHEN e."Accepted" = 0 THEN 1 ELSE 0 END) AS not_accepted_customers,
    ROUND(
        100.0 * SUM(CASE WHEN e."Accepted" = 1 THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS conversion_rate_pct
FROM dwh."Fact_Campaign_Engagement" e
JOIN dwh."Dim_Promotion" p
    ON p."PromotionKey" = e."PromotionKey"
WHERE e."PromotionKey" <> -1
GROUP BY
    p."PromotionKey",
    p."PromotionCode",
    p."PromotionName";


-- 2) SENSIBILITE DES CLIENTS AUX OFFRES
-- DSR = achats via offres / total achats * 100.
-- Les clients avec zero achat ont un DSR de 0%, comme dans le catalogue KPI.
-- Les seuils Faible/Moyen/Eleve ne sont pas fixes ici :
-- ils doivent etre confirmes avec le membre A avant d'ajouter une segmentation.
CREATE OR REPLACE VIEW dwh.vw_customer_sensitivity AS
SELECT
    c."CustomerKey",
    c."SourceCustomerID",
    c."Education",
    c."MaritalStatus",
    c."Income",
    COALESCE(c."NumDealsPurchases", 0) AS deals_purchases,
    (
        COALESCE(c."NumDealsPurchases", 0)
        + COALESCE(c."NumWebPurchases", 0)
        + COALESCE(c."NumCatalogPurchases", 0)
        + COALESCE(c."NumStorePurchases", 0)
    ) AS total_purchases,
    COALESCE(s.total_spending, 0)::NUMERIC(14,2) AS total_spending,
    CASE
        WHEN (
            COALESCE(c."NumDealsPurchases", 0)
            + COALESCE(c."NumWebPurchases", 0)
            + COALESCE(c."NumCatalogPurchases", 0)
            + COALESCE(c."NumStorePurchases", 0)
        ) = 0 THEN 0
        ELSE ROUND(
            100.0 * COALESCE(c."NumDealsPurchases", 0)
            / NULLIF(
                COALESCE(c."NumDealsPurchases", 0)
                + COALESCE(c."NumWebPurchases", 0)
                + COALESCE(c."NumCatalogPurchases", 0)
                + COALESCE(c."NumStorePurchases", 0),
                0
            ),
            2
        )
    END AS discount_sensitivity_ratio_pct
FROM dwh."Dim_Customer" c
LEFT JOIN (
    SELECT
        "CustomerKey",
        SUM("SpendingAmount") AS total_spending
    FROM dwh."Fact_Sales"
    GROUP BY "CustomerKey"
) s
    ON s."CustomerKey" = c."CustomerKey";


-- 3) ANALYSE DES DEPENSES PAR CATEGORIE DE PRODUIT
-- Indicateurs disponibles : depenses, clients contributeurs,
-- depense moyenne par client et part dans les depenses totales.
-- Ce n'est PAS une elasticite-prix : prix et taux de remise absents du dataset.
CREATE OR REPLACE VIEW dwh.vw_product_spending_analysis AS
WITH product_totals AS (
    SELECT
        p."ProductKey",
        p."ProductCategory",
        p."SourceColumn",
        COUNT(DISTINCT f."CustomerKey") AS customers_count,
        SUM(f."SpendingAmount") AS total_spending,
        AVG(f."SpendingAmount") AS average_spending_per_customer
    FROM dwh."Fact_Sales" f
    JOIN dwh."Dim_Product" p
        ON p."ProductKey" = f."ProductKey"
    GROUP BY
        p."ProductKey",
        p."ProductCategory",
        p."SourceColumn"
)
SELECT
    "ProductKey",
    "ProductCategory",
    "SourceColumn",
    customers_count,
    total_spending::NUMERIC(14,2) AS total_spending,
    ROUND(average_spending_per_customer, 2) AS average_spending_per_customer,
    ROUND(
        100.0 * total_spending
        / NULLIF(SUM(total_spending) OVER (), 0),
        2
    ) AS spending_share_pct
FROM product_totals;


-- 4) CONTROLES RAPIDES APRES CREATION
-- Executer ces SELECT apres le CREATE VIEW pour verifier les resultats.
-- SELECT * FROM dwh.vw_campaign_performance ORDER BY "PromotionKey";