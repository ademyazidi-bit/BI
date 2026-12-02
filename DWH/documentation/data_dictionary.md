# Dictionnaire de données — Marketing Data Warehouse

## Introduction

Ce document décrit les tables des schémas `raw`, `cleaned` et `dwh` d’après les scripts SQL et Python du projet. Les types et contraintes de `dwh` sont définis explicitement en SQL. Les tables `raw` et `cleaned` sont créées par `pandas.to_sql` : leur type SQL effectif et leur nullabilité sont donc indiqués « Non vérifié ». Aucun catalogue PostgreSQL n’a été interrogé.

## 1. Schéma `raw`

### `raw.marketing_campaign_raw`

**Rôle.** Conserver les données source avant nettoyage, avec les métadonnées du chargement.

**Granularité.** Une ligne par enregistrement lu dans le CSV, prévu comme une observation client. Aucune unicité n’est imposée.

**Dictionnaire des colonnes.** `load_raw.py` lit le CSV tabulé avec `dtype=str`, ajoute `loaded_at` et `source_file`, puis crée/remplace la table par `to_sql`. Le script ne déclare aucune PK, FK, contrainte `NOT NULL` ou valeur par défaut. Les types SQL réels et la nullabilité sont **Non vérifié**.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `ID` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Identifiant client de la source. |
| `Year_Birth` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Année de naissance source. |
| `Education` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Niveau d’études source. |
| `Marital_Status` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Statut matrimonial source. |
| `Income` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Revenu source; le CSV peut contenir des valeurs manquantes. |
| `Kidhome` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’enfants à domicile. |
| `Teenhome` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’adolescents à domicile. |
| `Dt_Customer` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Date d’inscription du client sous sa forme source. |
| `Recency` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Récence d’achat en jours selon la source. |
| `MntWines` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées du client pour la catégorie vins. |
| `MntFruits` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées du client pour la catégorie fruits. |
| `MntMeatProducts` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées du client pour la catégorie viande. |
| `MntFishProducts` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées du client pour la catégorie poisson. |
| `MntSweetProducts` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées du client pour la catégorie confiseries. |
| `MntGoldProds` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées du client pour les produits d’or. |
| `NumDealsPurchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats associés à des offres. |
| `NumWebPurchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats Web. |
| `NumCatalogPurchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats par catalogue. |
| `NumStorePurchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats en magasin. |
| `NumWebVisitsMonth` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre de visites Web mensuelles. |
| `AcceptedCmp3` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur source d’acceptation de la campagne 3. |
| `AcceptedCmp4` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur source d’acceptation de la campagne 4. |
| `AcceptedCmp5` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur source d’acceptation de la campagne 5. |
| `AcceptedCmp1` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur source d’acceptation de la campagne 1. |
| `AcceptedCmp2` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur source d’acceptation de la campagne 2. |
| `Complain` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur de réclamation source. |
| `Z_CostContact` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Valeur source relative au coût de contact. |
| `Z_Revenue` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Valeur source relative au revenu. |
| `Response` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur de réponse distinct des cinq colonnes `AcceptedCmp*`. |
| `loaded_at` | Non vérifié — horodatage Python passé à `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Horodatage UTC ajouté au chargement. |
| `source_file` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nom du fichier chargé, sans chemin complet. |

## 2. Schéma `cleaned`

### `cleaned.marketing_campaign_cleaned`

**Rôle.** Fournir les données dédupliquées, typées et normalisées utilisées pour charger les dimensions.

**Granularité.** Une ligne par client conservé après suppression des doublons et des lignes sans identifiant ou date d’inscription valide. Les métadonnées `loaded_at` et `source_file` sont conservées depuis RAW.

**Dictionnaire des colonnes.** Le script remplace la table à chaque exécution avec `to_sql`. Il ne déclare aucune PK, FK, contrainte `NOT NULL` ou valeur par défaut. Le type SQL et la nullabilité effectifs sont **Non vérifié**. Les transformations décrites correspondent au code Python, pas à des contraintes SQL.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `customer_id` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | `ID` converti en entier; lignes sans identifiant valide supprimées. |
| `year_birth` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Année convertie en entier; valeurs inférieures à 1940 remplacées par la médiane admissible. |
| `education` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Niveau harmonisé; `2n Cycle` devient `Master`; valeurs non répertoriées deviennent `Other`. |
| `marital_status` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Statut harmonisé; `Alone` devient `Single`, `Absurd` et `YOLO` deviennent `Other`; valeurs non répertoriées deviennent `Other`. |
| `income` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Valeurs manquantes ou supérieures à 200000 imputées par la médiane calculée sur les valeurs admissibles. |
| `kidhome` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’enfants à domicile, converti en entier; valeurs manquantes remplacées par 0. |
| `teenhome` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’adolescents à domicile, converti en entier; valeurs manquantes remplacées par 0. |
| `dt_customer` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Date d’inscription convertie en date; lignes aux dates invalides supprimées. |
| `recency` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Récence d’achat en jours; valeurs manquantes remplacées par 0. |
| `mnt_wines` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées en vins; valeurs manquantes remplacées par 0. |
| `mnt_fruits` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées en fruits; valeurs manquantes remplacées par 0. |
| `mnt_meat_products` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées en viande; valeurs manquantes remplacées par 0. |
| `mnt_fish_products` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées en poisson; valeurs manquantes remplacées par 0. |
| `mnt_sweet_products` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées en confiseries; valeurs manquantes remplacées par 0. |
| `mnt_gold_prods` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Dépenses agrégées en produits d’or; valeurs manquantes remplacées par 0. |
| `num_deals_purchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats liés à des offres; valeurs manquantes remplacées par 0. |
| `num_web_purchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats Web; valeurs manquantes remplacées par 0. |
| `num_catalog_purchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats par catalogue; valeurs manquantes remplacées par 0. |
| `num_store_purchases` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre d’achats en magasin; valeurs manquantes remplacées par 0. |
| `num_web_visits_month` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Nombre de visites Web mensuelles; valeurs manquantes remplacées par 0. |
| `accepted_cmp3` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur entier 0/1 d’acceptation de la campagne 3; valeurs manquantes remplacées par 0. |
| `accepted_cmp4` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur entier 0/1 d’acceptation de la campagne 4; valeurs manquantes remplacées par 0. |
| `accepted_cmp5` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur entier 0/1 d’acceptation de la campagne 5; valeurs manquantes remplacées par 0. |
| `accepted_cmp1` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur entier 0/1 d’acceptation de la campagne 1; valeurs manquantes remplacées par 0. |
| `accepted_cmp2` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur entier 0/1 d’acceptation de la campagne 2; valeurs manquantes remplacées par 0. |
| `complain` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur de réclamation converti en entier; valeurs manquantes remplacées par 0. |
| `z_cost_contact` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Valeur source de coût de contact convertie en entier; valeurs manquantes remplacées par 0. |
| `z_revenue` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Valeur source de revenu convertie en entier; valeurs manquantes remplacées par 0. |
| `response` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Indicateur de réponse converti en entier; valeurs manquantes remplacées par 0. |
| `loaded_at` | Non vérifié — hérité de RAW | Aucune déclarée; nullabilité effective non vérifiée. | Horodatage du chargement RAW. |
| `source_file` | Non vérifié — hérité de RAW | Aucune déclarée; nullabilité effective non vérifiée. | Nom du fichier source. |
| `is_income_imputed` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Booléen vrai lorsque `income` était manquant ou supérieur à 200000. |
| `is_birth_imputed` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Booléen vrai lorsque `year_birth` était inférieur à 1940. |
| `promo_code` | Non vérifié — créé par `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Campagne acceptée retenue par priorité; `NO_PROMOTION` si aucune acceptation n’est trouvée. |
| `cleaned_at` | Non vérifié — horodatage Python passé à `to_sql` | Aucune déclarée; nullabilité effective non vérifiée. | Horodatage UTC de l’étape de nettoyage. |

## 3. Schéma `dwh`

Les six tables ci-dessous sont définies dans `DWH/create_tables.sql` et `SQL/create_dwh.sql`; les deux définitions concordent. Les types et contraintes indiqués sont ceux du DDL. Les scripts ne déclarent aucune valeur par défaut, sauf la génération par identité des clés `CustomerKey` et `ProductKey`.

### `dwh."Dim_Customer"`

**Rôle.** Dimension descriptive des clients; le chargeur applique une mise à jour de type 1.

**Granularité.** Une ligne par `SourceCustomerID`.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `CustomerKey` | `INTEGER GENERATED BY DEFAULT AS IDENTITY` | PK `pk_dim_customer`; clé générée par identité; non NULL par la PK. | Clé substitut du client. |
| `SourceCustomerID` | `INTEGER` | `NOT NULL`; unique `uq_dim_customer_source_id`. | Identifiant client source (`customer_id`). |
| `YearBirth` | `SMALLINT` | Nullable. | Année de naissance nettoyée. |
| `Education` | `VARCHAR(50)` | Nullable. | Niveau d’études harmonisé. |
| `MaritalStatus` | `VARCHAR(50)` | Nullable. | Statut matrimonial harmonisé. |
| `Income` | `NUMERIC(12,2)` | Nullable. | Revenu du client, converti en `NUMERIC(12,2)` par le chargeur. |
| `Kidhome` | `SMALLINT` | Nullable. | Nombre d’enfants à domicile. |
| `Teenhome` | `SMALLINT` | Nullable. | Nombre d’adolescents à domicile. |
| `CustomerSince` | `DATE` | Nullable. | Date d’inscription du client, pas une date de vente. |
| `RecencyDays` | `SMALLINT` | Nullable. | Récence d’achat en jours. |
| `WebVisitsLastMonth` | `SMALLINT` | Nullable. | Nombre de visites Web mensuelles. |
| `NumDealsPurchases` | `SMALLINT` | Nullable. | Nombre d’achats associés à des offres. |
| `NumWebPurchases` | `SMALLINT` | Nullable. | Nombre d’achats Web. |
| `NumCatalogPurchases` | `SMALLINT` | Nullable. | Nombre d’achats par catalogue. |
| `NumStorePurchases` | `SMALLINT` | Nullable. | Nombre d’achats en magasin. |
| `Complain` | `BOOLEAN` | Nullable. | Indicateur de réclamation; le chargeur convertit la valeur source 0/1 en booléen. |

### `dwh."Dim_Product"`

**Rôle.** Dimension des catégories associées aux montants agrégés.

**Granularité.** Une ligne par catégorie source; aucune ligne ne représente un produit individuel.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `ProductKey` | `INTEGER GENERATED BY DEFAULT AS IDENTITY` | PK `pk_dim_product`; clé générée par identité; non NULL par la PK. | Clé substitut de la catégorie. |
| `ProductCategory` | `VARCHAR(30)` | `NOT NULL`; unique `uq_dim_product_category`. | Catégorie : Wines, Fruits, Meat, Fish, Sweets ou Gold. |
| `SourceColumn` | `VARCHAR(40)` | `NOT NULL`; unique `uq_dim_product_source_column`. | Colonne source correspondante : `MntWines`, `MntFruits`, `MntMeatProducts`, `MntFishProducts`, `MntSweetProducts` ou `MntGoldProds`. |

### `dwh."Dim_Time"`

**Rôle.** Dimension calendrier comprenant un membre spécial pour les dates inconnues.

**Granularité.** Une ligne par date calendrier générée, plus la ligne `TimeKey = -1`.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `TimeKey` | `INTEGER` | PK `pk_dim_time`; non NULL par la PK; sans identité ni valeur par défaut. | Clé au format `AAAAMMJJ`; `-1` identifie la date inconnue. |
| `CalendarDate` | `DATE` | Nullable; unique `uq_dim_time_calendar_date`. | Date calendrier; NULL pour `TimeKey = -1`. |
| `CalendarYear` | `SMALLINT` | Nullable. | Année civile; NULL pour `TimeKey = -1`. |
| `Quarter` | `SMALLINT` | Nullable. | Trimestre; NULL pour `TimeKey = -1`. |
| `Month` | `SMALLINT` | Nullable. | Numéro du mois; NULL pour `TimeKey = -1`. |
| `DayOfMonth` | `SMALLINT` | Nullable. | Jour du mois; NULL pour `TimeKey = -1`. |
| `MonthName` | `VARCHAR(9)` | Nullable. | Nom anglais du mois; NULL pour `TimeKey = -1`. |
| `IsUnknown` | `BOOLEAN` | `NOT NULL`. | Vrai pour le membre `-1`, faux pour les dates générées. |

### `dwh."Dim_Promotion"`

**Rôle.** Dimension des cinq campagnes source et du membre technique `NO_PROMOTION`.

**Granularité.** Une ligne par campagne ou membre spécial.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `PromotionKey` | `INTEGER` | PK `pk_dim_promotion`; non NULL par la PK; sans identité ni valeur par défaut. | Clés 1 à 5 pour `AcceptedCmp1` à `AcceptedCmp5`; `-1` pour le membre spécial. |
| `PromotionCode` | `VARCHAR(30)` | `NOT NULL`; unique `uq_dim_promotion_code`. | Nom technique `AcceptedCmpN` ou code `NO_PROMOTION`. |
| `PromotionName` | `VARCHAR(60)` | `NOT NULL`. | Libellé de campagne ou `No Promotion`. |
| `IsPlaceholder` | `BOOLEAN` | `NOT NULL`. | Vrai pour la clé `-1`; faux pour les campagnes 1 à 5. |

### `dwh."Fact_Sales"`

**Rôle.** Table de faits des dépenses par client et catégorie.

**Granularité.** Le DDL impose une ligne par combinaison client, catégorie, membre temporel et promotion au moyen de la PK composée. Le chargement effectif des faits n’est pas vérifié.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `CustomerKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_sales`; FK `fk_fact_sales_customer` vers `dwh."Dim_Customer"("CustomerKey")`. | Client associé aux dépenses. |
| `ProductKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_sales`; FK `fk_fact_sales_product` vers `dwh."Dim_Product"("ProductKey")`. | Catégorie de dépenses. |
| `TimeKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_sales`; FK `fk_fact_sales_time` vers `dwh."Dim_Time"("TimeKey")`. | Date de l’événement; `-1` si elle n’est pas disponible. |
| `PromotionKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_sales`; FK `fk_fact_sales_promotion` vers `dwh."Dim_Promotion"("PromotionKey")`. | Promotion attribuée; `-1` si l’attribution est inconnue. |
| `SpendingAmount` | `NUMERIC(14,2)` | `NOT NULL`. | Dépense agrégée du client pour la catégorie, issue du champ source associé. |

**Clé primaire composée :** (`CustomerKey`, `ProductKey`, `TimeKey`, `PromotionKey`).

### `dwh."Fact_Campaign_Engagement"`

**Rôle.** Table de faits des indicateurs d’acceptation des campagnes.

**Granularité.** Le DDL impose une ligne par client, campagne et membre temporel au moyen de la PK composée. Le chargement effectif des faits n’est pas vérifié.

| Colonne | Type SQL | Clés et contraintes | Description fonctionnelle |
|---|---|---|---|
| `CustomerKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_campaign_engagement`; FK `fk_fact_campaign_engagement_customer` vers `dwh."Dim_Customer"("CustomerKey")`. | Client concerné. |
| `PromotionKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_campaign_engagement`; FK `fk_fact_campaign_engagement_promotion` vers `dwh."Dim_Promotion"("PromotionKey")`. | Campagne concernée, clé 1 à 5. |
| `TimeKey` | `INTEGER` | `NOT NULL`; PK `pk_fact_campaign_engagement`; FK `fk_fact_campaign_engagement_time` vers `dwh."Dim_Time"("TimeKey")`. | Date d’événement; `-1` si elle n’est pas fournie. |
| `Accepted` | `SMALLINT` | `NOT NULL`; contrainte `CHECK` `ck_fact_campaign_engagement_accepted` : valeur 0 ou 1. | Indicateur d’acceptation : 1 accepté, 0 non accepté. |

**Clé primaire composée :** (`CustomerKey`, `PromotionKey`, `TimeKey`).

## 4. Relations entre les tables

Les clés étrangères définissent les relations suivantes, de la table de faits vers ses dimensions :

| Table de faits | Clé étrangère | Table référencée |
|---|---|---|
| `Fact_Sales` | `CustomerKey` | `Dim_Customer.CustomerKey` |
| `Fact_Sales` | `ProductKey` | `Dim_Product.ProductKey` |
| `Fact_Sales` | `TimeKey` | `Dim_Time.TimeKey` |
| `Fact_Sales` | `PromotionKey` | `Dim_Promotion.PromotionKey` |
| `Fact_Campaign_Engagement` | `CustomerKey` | `Dim_Customer.CustomerKey` |
| `Fact_Campaign_Engagement` | `PromotionKey` | `Dim_Promotion.PromotionKey` |
| `Fact_Campaign_Engagement` | `TimeKey` | `Dim_Time.TimeKey` |

Chaque fait référence une ligne de chacune de ses dimensions. Une dimension peut être référencée par plusieurs faits. Aucune relation directe entre dimensions n’est déclarée.

## 5. Règles métier et limites du modèle

### Dépenses, transactions et dates

Les colonnes `Mnt*` sont des dépenses agrégées par client et catégorie. `Fact_Sales` ne représente donc pas des ventes transactionnelles. La source ne contient ni identifiant de transaction, ni date de vente, ni quantité, ni identifiant de produit individuel, ni rattachement des dépenses à une campagne. Les comptes d’achats par canal et les achats avec offres ne sont pas des quantités de produits; les recopier sur chaque catégorie gonflerait les totaux.

`TimeKey = -1` identifie la date inconnue ou indisponible. Le chargeur crée cette ligne avec `IsUnknown = TRUE` et les autres attributs calendaires à NULL. Il génère aussi, par défaut, chaque date du 1er janvier 2012 au 31 décembre 2015 inclus. `Dt_Customer` est une date d’inscription et ne constitue pas une date de vente ou d’acceptation d’une campagne.

### Promotions et acceptations

`PromotionKey = -1` correspond à `NO_PROMOTION` / `No Promotion` dans la dimension. Pour `Fact_Sales`, cette clé doit être interprétée comme une attribution promotionnelle inconnue, et non comme la preuve qu’aucune promotion n’a influencé les dépenses.

La source ne comporte pas `Promo_Code`; le nettoyage le calcule en examinant les indicateurs dans cet ordre : `AcceptedCmp5`, `AcceptedCmp4`, `AcceptedCmp3`, `AcceptedCmp2`, puis `AcceptedCmp1`. Le premier indicateur non NULL égal à 1 détermine le code; sinon le code est `NO_PROMOTION`. Cette règle retient une seule campagne et ne représente pas les acceptations multiples.

Les cinq colonnes `AcceptedCmpN` sont les indicateurs de campagne. Dans CLEANED, elles sont converties en entiers et les valeurs manquantes sont remplacées par 0. Le DDL impose à `Fact_Campaign_Engagement.Accepted` les valeurs 0 ou 1. `Response` est un autre indicateur source; il ne remplace aucun des cinq indicateurs de campagne.

### Chargement des dimensions et vérification des faits

Le chargeur de `Dim_Customer` effectue un upsert sur `SourceCustomerID`; en cas de conflit, il met à jour les attributs descriptifs, sans modifier `CustomerKey`. Celui de `Dim_Promotion` effectue un upsert sur `PromotionKey` et met à jour `PromotionCode`, `PromotionName` et `IsPlaceholder`. Ces opérations implémentent une mise à jour de type 1 : elles remplacent les valeurs courantes sans conserver d’historique. Le chargeur de `Dim_Product` effectue un upsert sur `ProductCategory` et met à jour `SourceColumn`.

Le chargeur de `Dim_Time` génère sa plage par défaut de 2012 à 2015; `Dim_Product` contient six catégories, pas des produits individuels. Aucun script SQL de vue n’a été recensé. Les tables temporaires `tmp_dim_customer` et `tmp_dim_time` des chargeurs sont des objets de travail et ne font pas partie des tables permanentes documentées.

`ETL/main.py` appelle `ETL/facts/load_facts.py` uniquement si ce fichier existe. Il est absent des fichiers inspectés; l’étape des faits est alors ignorée. Les grains de `Fact_Sales` et `Fact_Campaign_Engagement` décrivent les clés primaires et le modèle prévu par le DDL, pas des lignes effectivement chargées.

La devise n’est pas spécifiée dans la source. Les types SQL, contraintes et nullabilités effectifs des tables RAW et CLEANED restent **Non vérifié**, car elles sont créées dynamiquement par Pandas et aucune structure PostgreSQL en cours d’exécution n’a été interrogée.
