import pandas as pd
import numpy as np

# Генерируем синтетический датафрейм транзакций
np.random.seed(42)
n_rows = 500

df = pd.DataFrame({
    'user_id': np.random.choice([101, 102, 103, 104, 105], size=n_rows),
    'timestamp': pd.date_range(start='2026-06-01', end='2026-12-01', periods=n_rows),
    'amount': np.round(np.random.lognormal(mean=7.5, sigma=0.8, size=n_rows), 2),
    'category': np.random.choice(['Food', 'Electronics', 'Clothes', 'Transport'], size=n_rows),
    'tx_type': np.random.choice(['expense', 'income'], p=[0.85, 0.15], size=n_rows)
})

# Фиксируем точку отсечения (момент прогноза), чтобы избежать утечки данных
cutoff_date = pd.to_datetime('2026-12-02')
df = df[df['timestamp'] < cutoff_date].sort_values(['user_id', 'timestamp'])

print("Пример сырых транзакций:")
print(df.head(5), "\n")

# ==============================================================================
# КЕЙС: КРЕДИТНЫЙ СКОРИНГ (SCORING)
# Фокус: стабильность доходов и долговая/расходная нагрузка за весь период
# ==============================================================================
income_agg = df[df['tx_type'] == 'income'].groupby('user_id').agg(
    total_income=('amount', 'sum'),
    income_std=('amount', 'std'),   # Разброс (нестабильность) поступлений
    income_mean=('amount', 'mean')
).reset_index()

expense_agg = expenses.groupby('user_id').agg(
    total_expense=('amount', 'sum')
).reset_index()

scoring_features = pd.merge(income_agg, expense_agg, on='user_id', how='outer').fillna(0)

# Относительный признак: доля расходов от доходов
scoring_features['expense_to_income_ratio'] = np.round(
    scoring_features['total_expense'] / (scoring_features['total_income'] + 1e-5), 2
)

# Относительный признак: коэффициент вариации дохода (стабильность заработка)
scoring_features['income_cv'] = np.round(
    scoring_features['income_std'] / (scoring_features['income_mean'] + 1e-5), 2
)

print("--- Признаки для СКОРИНГА (уровень: Клиент) ---")
print(scoring_features[['user_id', 'total_income', 'expense_to_income_ratio', 'income_cv']], "\n")
