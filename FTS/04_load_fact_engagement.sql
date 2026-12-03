
INSERT INTO dwh."Fact_Campaign_Engagement"
(
    "CustomerKey",
    "PromotionKey",
    "TimeKey",
    "Accepted"
)
SELECT
    dc."CustomerKey",
    v."PromotionKey",
    -1,
    v."Accepted"
FROM cleaned.marketing_campaign_cleaned c

JOIN dwh."Dim_Customer" dc
    ON dc."SourceCustomerID" = c.customer_id

CROSS JOIN LATERAL
(
    VALUES
        (1, COALESCE(c.accepted_cmp1, 0)),
        (2, COALESCE(c.accepted_cmp2, 0)),
        (3, COALESCE(c.accepted_cmp3, 0)),
        (4, COALESCE(c.accepted_cmp4, 0)),
        (5, COALESCE(c.accepted_cmp5, 0))
) AS v("PromotionKey", "Accepted")

ON CONFLICT
(
    "CustomerKey",
    "PromotionKey",
    "TimeKey"
)
DO UPDATE SET
    "Accepted" = EXCLUDED."Accepted";
