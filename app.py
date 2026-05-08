import os
import pandas as pd
import streamlit as st

from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.recommendation_agent import RecommendationAgent
from agents.report_agent import ReportAgent

st.set_page_config(
    page_title='AI 电商数据分析 Agent',
    layout='wide'
)

st.title('AI 电商数据分析 Agent MVP')

st.markdown('上传销售 CSV 文件，自动生成分析与 AI 日报。')

uploaded_file = st.file_uploader(
    '上传销售 CSV 文件',
    type=['csv']
)

sample_path = 'data/sales.csv'

if st.button('使用示例数据'):
    uploaded_file = open(sample_path, 'rb')

if uploaded_file:

    os.makedirs('data', exist_ok=True)

    save_path = 'data/upload_sales.csv'

    with open(save_path, 'wb') as f:
        f.write(uploaded_file.read())

    st.success('文件上传成功')

    data_agent = DataAgent(save_path)

    raw_df = data_agent.load_data()

    processed_df = data_agent.preprocess(raw_df)

    st.subheader('销售数据预览')
    st.dataframe(processed_df)

    analysis_agent = AnalysisAgent()

    analysis_result = analysis_agent.analyze_sales(processed_df)

    anomalies = analysis_agent.detect_anomalies(processed_df)

    st.subheader('核心指标')

    col1, col2, col3 = st.columns(3)

    col1.metric('总销售额', analysis_result['total_sales'])
    col2.metric('总订单量', analysis_result['total_orders'])
    col3.metric('平均 ROI', analysis_result['avg_roi'])

    st.subheader('类目销售额')

    category_df = pd.DataFrame(
        analysis_result['category_sales'].items(),
        columns=['Category', 'Sales']
    )

    st.bar_chart(category_df.set_index('Category'))

    st.subheader('异常检测')

    if anomalies:
        for item in anomalies:
            st.warning(item)
    else:
        st.success('未发现异常')

    recommendation_agent = RecommendationAgent()

    recommendations = recommendation_agent.generate_recommendations(
        analysis_result,
        anomalies
    )

    st.subheader('AI 运营建议')

    for rec in recommendations:
        st.info(rec)

    if st.button('生成 AI 日报'):

        with st.spinner('AI 正在生成日报...'):

            report_agent = ReportAgent()

            report = report_agent.generate_ai_summary(
                analysis_result,
                anomalies,
                recommendations
            )

            os.makedirs('reports', exist_ok=True)

            report_path = 'reports/daily_report.md'

            with open(report_path, 'w', encoding='utf-8') as f:
                f.write(report)

            st.subheader('AI 日报')

            st.markdown(report)

            st.success('日报生成成功')