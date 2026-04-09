import streamlit as st

st.set_page_config(page_title="Тест", layout="wide")

st.sidebar.header("Боковая панель")
st.sidebar.subheader("Формат клуба")
st.sidebar.selectbox("Выберите", ["A", "B", "C"])
st.sidebar.slider("Количество входов", 0, 100, 50)
st.sidebar.number_input("Средний чек", value=1000)

st.title("Основная область")
st.write("Если текст в боковой панели серый — проблема в браузере.")

st.markdown(
    "<h3 style='color: #FF4C24;'>📊 Инвестиционная аналитика</h3>",
    unsafe_allow_html=True
)

col_left, col_right = st.columns([1.6, 1])

# ================================
# ГРАФИК ОКУПАЕМОСТИ
# ================================
with col_left:
    st.subheader("Прогноз окупаемости")

    months = list(range(0, 25))
    cumulative_cashflow = [-total_investments + net_profit * m for m in months]

    fig_cf = go.Figure()
    fig_cf.add_trace(go.Scatter(
        x=months,
        y=cumulative_cashflow,
        mode='lines+markers',
        name='Накопленный денежный поток',
        line=dict(color='#FF4C24', width=4),
        marker=dict(size=6)
    ))

    fig_cf.add_hline(y=0, line_dash="dash", line_color="gray")

    fig_cf.update_layout(
        paper_bgcolor='#ECF0ED',
        plot_bgcolor='#FFFFFF',
        xaxis_title="Месяцы",
        yaxis_title="Баланс, ₽",
        margin=dict(l=10, r=10, t=30, b=10),
        height=420
    )

    st.plotly_chart(fig_cf, use_container_width=True)

# ================================
# СТРУКТУРА ВЫРУЧКИ
# ================================
with col_right:
    st.subheader("Структура выручки")

    labels = ['Вход в игру', 'Бар', 'Кальян']
    values = [rev_vkhody, rev_bar, rev_hookah]
    colors = ['#FF4C24', '#FF7A5C', '#CC3A1A']

    fig_rev = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.55,
        marker=dict(colors=colors),
        textinfo='percent',
        hovertemplate='%{label}: %{value:,.0f} ₽<extra></extra>'
    )])

    fig_rev.update_layout(
        paper_bgcolor='#ECF0ED',
        margin=dict(l=10, r=10, t=30, b=10),
        height=420,
        showlegend=True
    )

    st.plotly_chart(fig_rev, use_container_width=True)

# ================================
# ЮНИТ-ЭКОНОМИКА
# ================================
st.markdown(
    "<h3 style='color: #FF4C24;'>📈 Юнит-экономика</h3>",
    unsafe_allow_html=True
)

avg_revenue_per_guest = total_revenue / vkhody if vkhody else 0
profit_margin = (net_profit / total_revenue * 100) if total_revenue else 0
opex_ratio = (total_opex / total_revenue * 100) if total_revenue else 0
tax_ratio = (tax_amount / total_revenue * 100) if total_revenue else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Доход на гостя", f"{avg_revenue_per_guest:,.0f} ₽".replace(",", " "))
col2.metric("Маржинальность", f"{profit_margin:.1f}%")
col3.metric("Доля расходов", f"{opex_ratio:.1f}%")
col4.metric("Налоговая нагрузка", f"{tax_ratio:.1f}%")
