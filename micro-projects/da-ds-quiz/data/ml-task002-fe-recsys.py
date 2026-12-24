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
# КЕЙС: РАНЖИРОВАНИЕ И РЕКОМЕНДАЦИИ (RECSYS)
# Фокус: взаимодействие в паре «Клиент — Категория» и отклонение от среднего чека
# ==============================================================================
# Считаем общий профиль клиента
user_profile = expenses.groupby('user_id').agg(
    user_total_tx=('amount', 'count'),
    user_median_check=('amount', 'median')
).reset_index()

# Считаем статистику в разрезе пары (user_id, category)
user_cat_features = expenses.groupby(['user_id', 'category']).agg(
    cat_tx_count=('amount', 'count'),
    cat_mean_check=('amount', 'mean')
).reset_index()

recsys_features = pd.merge(user_cat_features, user_profile, on='user_id')

# Относительный поведенческий признак: доля покупок этой категории у клиента
recsys_features['cat_affinity_share'] = np.round(
    recsys_features['cat_tx_count'] / recsys_features['user_total_tx'], 2
)

# Относительный признак: насколько средний чек в категории выше/ниже обычного чека клиента
recsys_features['check_diff_ratio'] = np.round(
    recsys_features['cat_mean_check'] / recsys_features['user_median_check'], 2
)

print("--- Признаки для РАНЖИРОВАНИЯ (уровень: Клиент — Категория) ---")
print(recsys_features[['user_id', 'category', 'cat_affinity_share', 'check_diff_ratio']].head(8))
