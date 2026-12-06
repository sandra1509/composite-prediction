import streamlit as st
import pandas as pd
import joblib
import json

# Загружаем модели и данные
model_modul = joblib.load('model_modul.joblib')
model_prochnost = joblib.load('model_prochnost.joblib')

with open('columns.json', 'r', encoding='utf-8') as f:
    cols_info = json.load(f)

ranges = pd.read_csv('feature_ranges.csv', index_col=0)

# Настройки страницы
st.set_page_config(page_title='Прогноз свойств композита', layout='wide')
st.title('Прогноз свойств композиционного материала')
st.markdown('Введите параметры состава и структуры, чтобы получить прогноз.')

# Функция для создания полей ввода
def make_inputs(cols, prefix):
    vals = {}
    for col in cols:
        if col in ranges.index:
            minv = float(ranges.loc[col, 'min'])
            maxv = float(ranges.loc[col, 'max'])
            meanv = float(ranges.loc[col, 'mean'])
        else:
            minv, maxv, meanv = 0.0, 1.0, 0.0
        step = (maxv - minv) / 100 if maxv > minv else 0.01
        vals[col] = st.number_input(col, min_value=minv, max_value=maxv,
                                    value=meanv, step=step,
                                    key=f'{prefix}_{col}')
    return vals

# Создаем две вкладки
tab1, tab2 = st.tabs(['Модуль упругости', 'Прочность при растяжении'])

with tab1:
    st.subheader('Модуль упругости при растяжении, ГПа')
    vals_mod = make_inputs(cols_info['cols_mod'], 'mod')
    if st.button('Спрогнозировать модуль'):
        X_mod = pd.DataFrame([vals_mod])[cols_info['cols_mod']]
        pred_mod = model_modul.predict(X_mod)[0]
        st.success(f'Прогнозируемый модуль упругости: **{pred_mod:.3f} ГПа**')

with tab2:
    st.subheader('Прочность при растяжении, МПа')
    vals_pro = make_inputs(cols_info['cols_pro'], 'pro')
    if st.button('Спрогнозировать прочность'):
        X_pro = pd.DataFrame([vals_pro])[cols_info['cols_pro']]
        pred_pro = model_prochnost.predict(X_pro)[0]
        st.success(f'Прогнозируемая прочность: **{pred_pro:.3f} МПа**')