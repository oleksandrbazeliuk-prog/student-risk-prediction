import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Оцінка ризику заборгованості", page_icon="🎓", layout="centered")

st.title("🎓 Оцінка ризику академічної заборгованості")
st.caption("Прототип системи раннього попередження на основі неособистих даних (дерево рішень)")

# Вибір етапу семестру (людські назви -> коди моделей)
stage_map = {
    "Початок семестру (оцінок ще немає)": "S1",
    "Після 1-го модуля (є перша оцінка)": "S2",
    "Перед сесією (є обидві оцінки)": "S3",
}

stage_label = st.selectbox(
    "На якому етапі семестру перевіряємо студента?",
    list(stage_map.keys())
)
sc_code = stage_map[stage_label]

# Завантаження відповідної моделі
@st.cache_resource
def load_model(code):
    return joblib.load(f"models/tree_{code}.joblib")

model = load_model(sc_code)

st.subheader("Введіть показники студента")
col1, col2 = st.columns(2)

with col1:
    failures = st.number_input("Попередні невдачі (failures)", min_value=0, max_value=4, value=0)
    studytime = st.slider("Час на навчання на тиждень (1–4)", min_value=1, max_value=4, value=2)
    absences = st.number_input("Кількість пропусків (absences)", min_value=0, max_value=100, value=2)

input_data = {"failures": failures, "studytime": studytime, "absences": absences}

with col2:
    if sc_code in ["S2", "S3"]:
        input_data["G1"] = st.slider("Оцінка за 1-й період (G1)", min_value=0, max_value=20, value=10)
    if sc_code == "S3":
        input_data["G2"] = st.slider("Оцінка за 2-й період (G2)", min_value=0, max_value=20, value=10)

# Поріг чутливості
st.divider()
threshold = st.slider(
    "Поріг спрацювання тривоги (нижчий = ловимо більше студентів із ризиком)",
    min_value=0.05, max_value=0.90, value=0.12, step=0.01
)

# Функція для витягування шляху рішень конкретного студента
def explain_decision(tree_model, X_df):
    feature_names = X_df.columns
    node_indicator = tree_model.decision_path(X_df)
    leaf_id = tree_model.apply(X_df)[0]
    node_index = node_indicator.indices[node_indicator.indptr[0]:node_indicator.indptr[1]]
    
    tree_ = tree_model.tree_
    rules = []
    for node_id in node_index:
        if leaf_id == node_id:
            continue
        col_name = feature_names[tree_.feature[node_id]]
        val = X_df.iloc[0][col_name]
        thr = tree_.threshold[node_id]
        sign = "≤" if val <= thr else ">"
        rules.append(f"`{col_name}` = {val} ({sign} {thr:.2f})")
    return rules

# Прогноз
if st.button("Оцінити ризик", type="primary", use_container_width=True):
    X_new = pd.DataFrame([input_data])
    prob = model.predict_proba(X_new)[0][1]
    
    st.metric(label="Ймовірність академічної заборгованості", value=f"{prob * 100:.1f}%")
    
    if prob >= threshold:
        st.error("⚠️ **Зона ризику.** Рекомендовано звернути увагу та провести консультацію зі студентом.")
    else:
        st.success("✅ **Низький ризик.** Поточні показники в межах норми.")
        
    # Пояснення рішення
    with st.expander("🔍 Чому модель прийняла таке рішення? (шлях по дереву)"):
        path_rules = explain_decision(model, X_new)
        if path_rules:
            for i, rule in enumerate(path_rules, 1):
                st.write(f"{i}. {rule}")
        else:
            st.write("Модель використала базову оцінку без додаткових розгалужень.")