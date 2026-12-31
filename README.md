# API-Based-website-toxicity-analysis

Projet de Master Informatique à l'université de Caen Normandie pour l'année 2024-2025.


<h2>Instructions with Docker (Recommended):</h2>
1)Go at the root of the project and type :

```
 docker compose up --build 
```

2)The app is hosted at [127.0.0.1:5500](http://127.0.0.1:5500)

<h2>Collecting the data</h2>
The data is collected using crawling methods on the web. Url and its contents are scraped using Selenium and analysed on different aspects. We put an emphasize on the api calls the website does.
After we analyze its contents, the results are stored in a local Sqlite3 database that will be used as our dataset for the classification model.

Data in the dataset is represented as follows :

| NB_API | NB_Origin_API | Country | Webcontent | PageRank | Score | Toxic |
| ------ | ------------- | ------- | ---------- | -------- | ----- | ----- |


<h2>Model</h2>
To begin a new training of the model :

```
pip install -r requirements.txt
```

Go to model/ and type :

```
python3 main.py
```
<h2>Screenshots</h2>

<img width="473" height="237" alt="image" src="https://github.com/user-attachments/assets/44fe1b33-9fd9-4451-9540-62b350868dbf" />


