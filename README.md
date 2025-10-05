# SEO Keyword AI Agent
This project automates SEO keyword research using n8n for backend orchestration and Streamlit for user interaction. 

**Setup needed before start:**
Docker --(Docker version 27.3.1, build ce12230)
Python --(Python 3.12.0)
Node.js --(v22.19.0)


**steps for self-hosting n8n:**
**1 --** Install Docker
**2 --** Search n8nio/n8n
**3 --** Pull the Container
**4 --** Once pulled, you can find it in the Images tab
**5 --** click 'Run'
**6 --** setup config to run the n8n (name, port, hostpath, Container Path)

You can import the SEO Keyword AI Agent.json file to create the workflow. Once the workflow appears on the canvas. click **Execute workflow**.

Refer to this GitHub repo for the entire documentation of n8n - https://github.com/czlonkowski/n8n-mcp

**For Interface**
**1 --** Install the requirements.txt
**2 --** In terminal run the below code -- **streamlit run Interface.py**
**3 --** Interface will open in the browser(You can input a keyword to get the 50 keyword candidates that are sorted by the least competition and most monthly search volume)
