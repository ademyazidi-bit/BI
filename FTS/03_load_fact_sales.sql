
INSERT INTO dwh."Fact_Sales"
(
    "CustomerKey",
    "ProductKey",
    "TimeKey",
    "PromotionKey",
    "SpendingAmount"
)
SELECT
    dc."CustomerKey",
    v."ProductKey",
    -1,
    -1,
    v."SpendingAmount"
FROM cleaned.marketing_campaign_cleaned c

JOIN dwh."Dim_Customer" dc
    ON dc."SourceCustomerID" = c.customer_id

CROSS JOIN LATERAL
(
    VALUES
        (1, COALESCE(c.mnt_wines, 0)),
        (2, COALESCE(c.mnt_fruits, 0)),
        (3, COALESCE(c.mnt_meat_products, 0)),
        (4, COALESCE(c.mnt_fish_products, 0)),
        (5, COALESCE(c.mnt_sweet_products, 0)),
        (6, COALESCE(c.mnt_gold_prods, 0))
) AS v("ProductKey", "SpendingAmount")

ON CONFLICT
(
    "CustomerKey",
    "ProductKey",
    "TimeKey",
    "PromotionKey"
)
DO UPDATE SET
    "SpendingAmount" = EXCLUDED."SpendingAmount";
