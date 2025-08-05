import streamlit as st
import pandas as pd
import plotly.express as px
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# Kết nối Google Sheets
scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
creds = ServiceAccountCredentials.from_json_keyfile_name("client_secret.json", scope)
client = gspread.authorize(creds)

sheet = client.open_by_url("https://docs.google.com/spreadsheets/d/1iIE5Xz8nUMyrp4mVplKlyUd0Hb7z9tCahGyVCTalGqI/edit?gid=1537992127#gid=1537992127")
data = sheet.sheet1.get_all_records()
df = pd.DataFrame(data)

# Tiền xử lý dữ liệu
df['report'] = pd.to_datetime(df['date of report'], errors='coerce')
df['month'] = df['report'].dt.strftime('%Y-%m')
df['born'] = pd.to_datetime(df['bornn'], errors='coerce')
df['age'] = ((datetime.today() - df['born']).dt.days / 365).fillna(0).astype(int)

# Nhóm tuổi
def classify_age(age):
    if age < 1:
        return "Nhũ nhi"
    elif age < 6:
        return "Trẻ nhỏ"
    elif age < 16:
        return "Trẻ lớn"
    else:
        return "Người lớn"

df['age_group'] = df['age'].apply(classify_age)

# Vẽ biểu đồ
st.title("Dashboard giám sát realtime")
fig = px.histogram(df, x='month', color='pathogen', barmode='group')
st.plotly_chart(fig)

fig2 = px.histogram(df, x='age_group', color='pathogen', barmode='group')
st.plotly_chart(fig2)
