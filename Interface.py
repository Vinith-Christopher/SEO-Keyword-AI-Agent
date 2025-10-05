
import streamlit as st
import requests
import pandas as pd
import base64

st.set_page_config(page_title='Keyword Research Agent', layout='centered')
st.title('SEO Keyword AI Agent')

n8n_url = st.text_input('n8n webhook URL', 'http://localhost:5678/webhook/keywords')
keyword = st.text_input('Seed keyword', ' ')

if st.button('Get Suggestions'):
    with st.spinner('Calling n8n webhook...'):
        try:
            resp = requests.post(n8n_url, json={'keyword': keyword}, timeout=30)
            resp.raise_for_status()
        except Exception as e:
            st.error(f'Failed to call webhook: {e}')
        else:
            try:
                data = resp.json()
            except Exception as e:
                st.error('Failed to parse JSON from n8n')
                st.write(resp.text)
            else:
                # Normalize payload shapes
                if isinstance(data, list) and len(data) > 0 and isinstance(data[0], dict) and 'json' in data[0]:
                    payload = data[0]['json']
                elif isinstance(data, dict) and 'json' in data:
                    payload = data['json']
                else:
                    payload = data

                suggestions = payload.get('results', [])
                if isinstance(suggestions, list) and len(suggestions) > 0:
                    df = pd.DataFrame(suggestions, columns=['Keyword'])
                    st.dataframe(df, width='stretch', height=500)

                    # CSV download (server-provided base64 preferred)
                    if payload.get('csv'):
                        csv_bytes = base64.b64decode(payload['csv'])
                        st.download_button('Download CSV', csv_bytes, file_name='keywords.csv', mime='text/csv')
                    else:
                        st.download_button('Download CSV', df.to_csv(index=False).encode('utf-8'), 'keywords.csv', 'text/csv')

                    # TXT download
                    if payload.get('txt'):
                        txt_bytes = base64.b64decode(payload['txt'])
                        st.download_button('Download TXT', txt_bytes, file_name='keywords.txt', mime='text/plain')
                    else:
                        st.download_button('Download TXT', '\n'.join(suggestions).encode('utf-8'), 'keywords.txt', 'text/plain')
                else:
                    st.warning('No suggestions returned.')
                    st.json(payload)
