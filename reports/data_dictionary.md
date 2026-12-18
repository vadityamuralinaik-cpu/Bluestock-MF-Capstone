# Bluestock Mutual Fund Analytics
## Data Dictionary – Day 2

### 1. Project Overview
This document describes the database tables, column names, data types, business definitions, and source datasets used in the Bluestock Mutual Fund Analytics project.

**Database:** SQLite  
**Database File:** `data/db/bluestock_mf.db`  
**Total Tables:** 11  
**Data Sources:** 10 cleaned CSV datasets.

---

### 2. Dimension Tables

#### 2.1 dim_fund
**Source:** `clean_fund_master.csv`

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme code; Primary Key |
| fund_house | TEXT | Mutual fund company name |
| scheme_name | TEXT | Mutual fund scheme name |
| category | TEXT | Fund category |
| sub_category | TEXT | Fund sub-category |
| plan | TEXT | Direct or Regular plan |
| launch_date | TEXT | Scheme launch date |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Annual expense ratio percentage |
| exit_load_pct | REAL | Exit load percentage |
| min_sip_amount | REAL | Minimum SIP investment |
| min_lumpsum_amount | REAL | Minimum lump-sum investment |
| fund_manager | TEXT | Fund manager name |
| risk_category | TEXT | Risk classification |
| sebi_category_code | TEXT | SEBI category code |

#### 2.2 dim_date
**Source:** Generated from NAV and transaction dates.

| Column | Data Type | Description |
|---|---|---|
| date_id | INTEGER | Unique date identifier; Primary Key |
| date | TEXT | Calendar date |
| year | INTEGER | Calendar year |
| month | INTEGER | Month number |
| month_name | TEXT | Month name |
| quarter | INTEGER | Calendar quarter |
| is_weekday | INTEGER | 1 for weekday, 0 for weekend |

---

### 3. Fact Tables

#### 3.1 fact_nav
**Source:** `clean_nav.csv`

| Column | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Auto-generated Primary Key |
| amfi_code | INTEGER | Fund scheme code; Foreign Key |
| date | TEXT | NAV date; Foreign Key to dim_date |
| nav | REAL | Net Asset Value |

#### 3.2 fact_transactions
**Source:** `clean_transactions.csv`

| Column | Data Type | Description |
|---|---|---|
| tx_id | INTEGER | Auto-generated Primary Key |
| investor_id | TEXT | Investor identifier |
| transaction_date | TEXT | Transaction date |
| amfi_code | INTEGER | Mutual fund scheme code |
| transaction_type | TEXT | SIP, Lumpsum, or Redemption |
| amount_inr | REAL | Transaction amount in INR |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| city_tier | TEXT | City classification |
| age_group | TEXT | Investor age group |
| gender | TEXT | Investor gender |
| annual_income_lakh | REAL | Annual income in lakh |
| payment_mode | TEXT | Transaction payment method |
| kyc_status | TEXT | KYC verification status |

#### 3.3 fact_performance
**Source:** `clean_performance.csv`

| Column | Data Type | Description |
|---|---|---|
| performance_id | INTEGER | Auto-generated Primary Key |
| amfi_code | INTEGER | Mutual fund scheme code |
| scheme_name | TEXT | Scheme name |
| fund_house | TEXT | Fund house |
| category | TEXT | Fund category |
| plan | TEXT | Investment plan |
| return_1yr_pct | REAL | One-year return percentage |
| return_3yr_pct | REAL | Three-year return percentage |
| return_5yr_pct | REAL | Five-year return percentage |
| benchmark_3yr_pct | REAL | Three-year benchmark return |
| alpha | REAL | Risk-adjusted excess return measure |
| beta | REAL | Market sensitivity measure |
| sharpe_ratio | REAL | Risk-adjusted return measure |
| sortino_ratio | REAL | Downside-risk-adjusted return |
| std_dev_ann_pct | REAL | Annualized standard deviation |
| max_drawdown_pct | REAL | Maximum observed drawdown |
| aum_crore | REAL | Assets under management in crore |
| expense_ratio_pct | REAL | Expense ratio percentage |
| morningstar_rating | INTEGER | Morningstar rating |
| risk_grade | TEXT | Risk classification |
| expense_ratio_flag | TEXT | Expense ratio validation flag |

#### 3.4 fact_aum
**Source:** `clean_aum.csv`

| Column | Data Type | Description |
|---|---|---|
| aum_id | INTEGER | Auto-generated Primary Key |
| date | TEXT | Reporting date |
| fund_house | TEXT | Mutual fund company |
| aum_lakh_crore | REAL | AUM in lakh crore |
| aum_crore | REAL | AUM in crore |
| num_schemes | INTEGER | Number of schemes |

#### 3.5 fact_sip
**Source:** `clean_monthly_sip.csv`

| Column | Data Type | Description |
|---|---|---|
| sip_id | INTEGER | Auto-generated Primary Key |
| month | TEXT | Reporting month |
| sip_inflow_crore | REAL | Monthly SIP inflow |
| active_sip_accounts_crore | REAL | Active SIP accounts |
| new_sip_accounts_lakh | REAL | New SIP accounts |
| sip_aum_lakh_crore | REAL | SIP assets under management |
| yoy_growth_pct | REAL | Year-over-year growth percentage |

#### 3.6 fact_category_inflows
**Source:** `clean_category_inflows.csv`

| Column | Data Type | Description |
|---|---|---|
| category_inflow_id | INTEGER | Auto-generated Primary Key |
| month | TEXT | Reporting month |
| category | TEXT | Mutual fund category |
| net_inflow_crore | REAL | Net investment inflow in crore |

#### 3.7 fact_folio_count
**Source:** `clean_folio_count.csv`

| Column | Data Type | Description |
|---|---|---|
| folio_id | INTEGER | Auto-generated Primary Key |
| month | TEXT | Reporting month |
| total_folios_crore | REAL | Total folios |
| equity_folios_crore | REAL | Equity folios |
| debt_folios_crore | REAL | Debt folios |
| hybrid_folios_crore | REAL | Hybrid folios |
| others_folios_crore | REAL | Other category folios |

#### 3.8 fact_portfolio_holdings
**Source:** `clean_portfolio_holdings.csv`

| Column | Data Type | Description |
|---|---|---|
| holding_id | INTEGER | Auto-generated Primary Key |
| amfi_code | INTEGER | Mutual fund scheme code |
| stock_symbol | TEXT | Stock ticker symbol |
| stock_name | TEXT | Company name |
| sector | TEXT | Industry sector |
| weight_pct | REAL | Portfolio allocation percentage |
| market_value_cr | REAL | Market value in crore |
| current_price_inr | REAL | Current stock price in INR |
| portfolio_date | TEXT | Portfolio reporting date |

#### 3.9 fact_benchmark
**Source:** `clean_benchmark_indices.csv`

| Column | Data Type | Description |
|---|---|---|
| benchmark_id | INTEGER | Auto-generated Primary Key |
| date | TEXT | Benchmark observation date |
| index_name | TEXT | Benchmark index name |
| close_value | REAL | Closing index value |

---

### 4. Database Relationships

- `dim_fund.amfi_code` → `fact_nav.amfi_code`
- `dim_fund.amfi_code` → `fact_transactions.amfi_code`
- `dim_fund.amfi_code` → `fact_performance.amfi_code`
- `dim_fund.amfi_code` → `fact_portfolio_holdings.amfi_code`
- `dim_date.date` → `fact_nav.date`
- `dim_date.date` → `fact_transactions.transaction_date`

Primary Keys uniquely identify records. Foreign Keys establish relationships between dimension and fact tables.

---

### 5. Data Quality Summary

| Dataset | Records |
|---|---:|
| Fund Master | 40 |
| NAV History | 64,320 |
| Investor Transactions | 32,778 |
| Scheme Performance | 40 |
| AUM by Fund House | 90 |
| Monthly SIP Inflows | 48 |
| Category Inflows | 144 |
| Industry Folio Count | 21 |
| Portfolio Holdings | 322 |
| Benchmark Indices | 8,050 |

Additional date dimension records: 1,608.

**Data quality observations:**
- Original raw datasets were preserved.
- Cleaned datasets were stored separately in `data/processed/`.
- NAV dates were standardized and missing dates were forward-filled.
- Duplicate records were checked and removed where applicable.
- Transaction types and KYC statuses were standardized.
- Expense ratio values were validated.
- Initial 12 missing SIP YoY growth values were preserved as expected missing values.
- Database foreign key integrity check returned zero violations.

---

### 6. Analytical SQL Queries

The project includes 10 analytical SQL queries:

1. Top 5 mutual funds by AUM.
2. Average NAV per month.
3. SIP year-over-year growth.
4. Transactions by state.
5. Funds with expense ratio below 1%.
6. Top 10 funds by three-year returns.
7. Category-wise AUM.
8. Monthly transaction analysis.
9. Top 10 stocks by portfolio weight.
10. Benchmark index performance.

---

### 7. Conclusion

The Bluestock Mutual Fund Analytics database was developed using SQLite and SQLAlchemy. Ten cleaned datasets were loaded into the database, supported by a date dimension and relational constraints.

Database integrity verification confirmed zero foreign key violations. Ten analytical SQL queries were executed to extract meaningful insights from the mutual fund datasets.