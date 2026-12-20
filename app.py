import streamlit as st
import pandas as pd
from research import sample_size, frequencies, cross_tab
st.set_page_config(page_title='IDESAM Research Toolkit', layout='wide')
tr = st.sidebar.radio('Language / Dil',['English','Türkçe']) == 'Türkçe'
def t(en, tur): return tur if tr else en
st.title('IDESAM Research Toolkit')
st.caption(t('Local survey analysis • v0.1.0','Yerel anket analizi • v0.1.0'))
a,b=st.tabs([t('Sample size','Örneklem'),t('CSV analysis','CSV analizi')])
with a:
    pop=st.number_input(t('Population (0 = unknown)','Evren (0 = bilinmiyor)'),min_value=0,value=10000)
    margin=st.slider(t('Margin of error (%)','Hata payı (%)'),1,15,5)
    confidence=st.selectbox(t('Confidence','Güven düzeyi'),[90,95,99],index=1)
    st.metric(t('Required sample','Gerekli örneklem'),sample_size(pop or None,margin/100,{90:1.645,95:1.96,99:2.576}[confidence]))
    st.caption(t('Simple random sampling; assumes proportion 0.5. No design effect or nonresponse adjustment.','Basit rastgele örnekleme; oran 0,5 varsayılır. Tasarım etkisi ve yanıtsızlık düzeltmesi yoktur.'))
with b:
    f=st.file_uploader(t('Upload CSV','CSV yükle'),type=['csv'])
    if f:
        try:
            df=pd.read_csv(f,dtype=str,keep_default_na=False)
            if not len(df.columns): raise ValueError('No columns')
            st.metric(t('Rows','Satır'),len(df)); st.dataframe(df.head(50))
            col=st.selectbox(t('Variable','Değişken'),df.columns)
            result=pd.DataFrame(frequencies(df[col]),columns=['value','count','percent'])
            st.dataframe(result); st.bar_chart(result.set_index('value')['count'])
            st.download_button('CSV',result.to_csv(index=False),'frequencies.csv')
            st.write(t('Missing values','Eksik değerler'),df.apply(lambda s:s.str.strip().eq('').sum()))
            if len(df.columns)>1:
                other=st.selectbox(t('Second variable','İkinci değişken'),[c for c in df.columns if c!=col])
                table=pd.crosstab(df[col].replace('',pd.NA),df[other].replace('',pd.NA)); st.dataframe(table)
        except Exception as e: st.error(str(e))
