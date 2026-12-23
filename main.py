from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, ConfusionMatrixDisplay

# Atakan Karagöz - BGP 215
OUT = Path(__file__).resolve().parent / 'outputs'
OUT.mkdir(exist_ok=True)
# Etiket 0: normal işlem; etiket 1: sahte işlem.
X, y = make_classification(n_samples=10000, n_features=10,
    n_informative=5, n_redundant=2, weights=[0.99, 0.01],
    flip_y=0, class_sep=1.5, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, stratify=y, random_state=42)
models = {
    'Cogunluk': DummyClassifier(strategy='most_frequent'),
    'Lojistik (balanced)': make_pipeline(StandardScaler(),
        LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42))
}
rows = []
for i, (name, model) in enumerate(models.items(), 1):
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    row = [name, accuracy_score(y_test, pred),
           precision_score(y_test, pred, zero_division=0),
           recall_score(y_test, pred, zero_division=0),
           f1_score(y_test, pred, zero_division=0)]
    rows.append(row)
    print(name, *[f'{v:.4f}' for v in row[1:]])
    fig, ax = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay.from_predictions(y_test, pred, labels=[0,1],
        display_labels=['Normal', 'Sahte'], cmap='Blues', colorbar=False, ax=ax)
    ax.set(title=name, xlabel='Tahmin', ylabel='Gerçek')
    fig.tight_layout()
    fig.savefig(OUT / f'confusion_{i}.png', dpi=150)
    plt.close(fig)
with (OUT / 'metrikler.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Model','Accuracy','Precision','Recall','F1'])
    writer.writerows(rows)
explanation = (
    'Test kümesindeki 3000 işlemin 2970 tanesi normal, 30 tanesi sahtedir. '
    'Her işleme normal diyen model %99 doğruluk elde eder. '
    'Ancak bu model hiçbir sahte işlemi yakalayamaz ve recall değeri sıfırdır. '
    'Sınıf ağırlıklı model azınlık sınıfına daha fazla önem verir, fakat yanlış alarmlar üretebilir. '
    'Bu nedenle accuracy tek başına yeterli değildir; precision, recall, F1 ve hata matrisi birlikte değerlendirilmelidir.')
(OUT / 'yorum.md').write_text(explanation+'\n', encoding='utf-8')
