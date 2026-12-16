# Импорт необходимых библиотек
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Шаг 1: Загрузка датасета из CSV
data_path = 'data.csv'  # Путь к вашему файлу
df = pd.read_csv(data_path)

# Шаг 2: Определение признаков и целевой переменной
# Пример: предполагаем, что последний столбец — это целевая переменная (например, 'target')
X = df.drop(columns=['target'])  # признаки (все столбцы, кроме целевой)
y = df['target']                # целевая переменная (бинарная: 0 или 1)

# Шаг 3: Разделение на обучающую и тестовую выборки
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Шаг 4: Обучение модели DecisionTreeClassifier
model = DecisionTreeClassifier(max_depth=10, random_state=42)
model.fit(X_train, y_train)

# Шаг 5: Предсказание на тестовой выборке
y_pred = model.predict(X_test)

# Шаг 6: Вычисление метрики точности (accuracy)
accuracy = accuracy_score(y_test, y_pred)

# Шаг 7: Вывод результата
print(f"Точность модели (accuracy): {accuracy:.4f}")
