# Курсова: ризик академічної заборгованості (дерева рішень)

## Структура папки
```
project/
├── risk_prediction_decision_tree.ipynb
├── requirements.txt
├── data/
│   └── student-por.csv        # з архіву UCI (розділювач «;»)
└── outputs/                   # створюється автоматично
```

## Запуск (Windows PowerShell)
```
cd project
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

## Запуск (macOS / Linux)
```
cd project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Браузер відкриє Jupyter Lab на http://localhost:8888. Відкрийте ноутбук і виконайте
**Run → Run All Cells**.

## Дані
1. Відкрийте https://archive.ics.uci.edu/dataset/320 і натисніть Download.
2. З архіву візьміть `student-por.csv` (або `student-mat.csv`) і покладіть у `data/`.
3. Якщо файлу немає, ноутбук спробує завантажити дані через `ucimlrepo` (потрібен інтернет).

Набір ліцензовано CC BY 4.0: у курсовій цитуйте Cortez P. (2008), https://doi.org/10.24432/C5TG7T.
