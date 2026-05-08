# AI 电商数据分析 Agent MVP

## 功能

- 上传 CSV 销售数据
- 自动分析销售额
- 自动计算 ROI
- 自动异常检测
- 自动生成运营建议
- AI 自动生成日报
- 可视化图表展示

## 安装

```bash
pip install -r requirements.txt
```

## 配置 API Key

复制 `.env.example` 为 `.env`

```bash
cp .env.example .env
```

然后填写：

```env
OPENAI_API_KEY=你的OpenAIKey
```

## 运行

```bash
streamlit run app.py
```

浏览器打开：

http://localhost:8501

## 技术栈

- Python
- Streamlit
- Pandas
- OpenAI API
- Multi-Agent Workflow