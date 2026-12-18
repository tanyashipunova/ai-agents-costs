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
# КЕЙС: ПРОГНОЗ ОТТОКА (CHURN)
# Фокус: падение активности в коротком окне (14 дней) относительно базы (90 дней)
# ==============================================================================
expenses = df[df['tx_type'] == 'expense'].copy()

# Считаем базовые агрегаты на уровне пользователя
churn_features = expenses.groupby('user_id').agg(
    last_tx_date=('timestamp', 'max'),
    tx_count_90d=('amount', lambda x: x[expenses.loc[x.index, 'timestamp'] >= cutoff_date - pd.Timedelta(days=90)].count()),
    tx_count_14d=('amount', lambda x: x[expenses.loc[x.index, 'timestamp'] >= cutoff_date - pd.Timedelta(days=14)].count()),
    spend_90d=('amount', lambda x: x[expenses.loc[x.index, 'timestamp'] >= cutoff_date - pd.Timedelta(days=90)].sum()),
    spend_14d=('amount', lambda x: x[expenses.loc[x.index, 'timestamp'] >= cutoff_date - pd.Timedelta(days=14)].sum())
).reset_index()

# Поведенческий признак: сколько дней прошло с последней покупки (Recency)
churn_features['recency_days'] = (cutoff_date - churn_features['last_tx_date']).dt.days

# Относительный признак: темп трат за 14 дней к среднедневному темпу за 90 дней
# (если < 1, клиент начал тратить меньше обычного)
daily_spend_14d = churn_features['spend_14d'] / 14.0
daily_spend_90d = churn_features['spend_90d'] / 90.0
churn_features['spend_velocity_ratio'] = np.round(daily_spend_14d / (daily_spend_90d + 1e-5), 2)

print("--- Признаки для ОТТОКА (уровень: Клиент) ---")
print(churn_features[['user_id', 'recency_days', 'tx_count_14d', 'spend_velocity_ratio']], "\n")
