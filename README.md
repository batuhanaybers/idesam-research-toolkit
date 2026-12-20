# IDESAM Research Toolkit

An early-stage, open-source toolkit for survey researchers. Version 0.1.0 provides sample size estimation, CSV frequency tables, missing-value summaries, cross-tabulations and charts. English and Turkish interface. Example data are synthetic.

## Run locally
Requires Python 3.10 or newer.

```sh
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Upload `example.csv` to try the analysis. Data are processed by the running Streamlit server; run locally for confidential data. Do not upload personal data to the public repository.

## Tests
`python -m unittest discover -s tests`

## Limitations
Sample size assumes simple random sampling and a proportion of 0.5. Frequency percentages exclude blank values. CSV input uses comma separators. No survey weights, inferential tests or SPSS export yet.

## Türkçe
Araştırmacılar için açık kaynak örneklem hesaplama ve CSV analiz aracı. Yukarıdaki kurulum komutlarıyla yerel olarak çalıştırılabilir. Hata bildirimleri ve katkılar GitHub Issues üzerinden yapılabilir.

## License
MIT (see repository LICENSE).
