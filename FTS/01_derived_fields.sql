
SELECT
    customer_id AS source_customer_id,

    COALESCE(mnt_wines, 0)
    + COALESCE(mnt_fruits, 0)
    + COALESCE(mnt_meat_products, 0)
    + COALESCE(mnt_fish_products, 0)
    + COALESCE(mnt_sweet_products, 0)
    + COALESCE(mnt_gold_prods, 0)
        AS total_customer_spending,

    COALESCE(num_deals_purchases, 0)
    + COALESCE(num_web_purchases, 0)
    + COALESCE(num_catalog_purchases, 0)
    + COALESCE(num_store_purchases, 0)
        AS total_purchases,

    CASE
        WHEN (
            COALESCE(num_deals_purchases, 0)
            + COALESCE(num_web_purchases, 0)
            + COALESCE(num_catalog_purchases, 0)
            + COALESCE(num_store_purchases, 0)
        ) = 0 THEN 0
        ELSE
            COALESCE(num_deals_purchases, 0) * 100.0
            / (
                COALESCE(num_deals_purchases, 0)
                + COALESCE(num_web_purchases, 0)
                + COALESCE(num_catalog_purchases, 0)
                + COALESCE(num_store_purchases, 0)
            )
    END AS dsr

FROM cleaned.marketing_campaign_cleaned;
