# Netflix Content Analytics Pipeline

## About the Project

Netflix Content Analytics Pipeline is a Dockerized data analytics application built using Python, Pandas, and NumPy. The project analyzes the Netflix Movies and TV Shows dataset and generates actionable insights related to content distribution, countries of origin, genres, and release trends.

The primary objective of this project is to demonstrate containerization using Docker while implementing a real-world data analytics workflow.

---

## Features

* Load and process Netflix content data
* Clean and validate dataset records
* Analyze Movies vs TV Shows distribution
* Identify top countries producing Netflix content
* Analyze most common genres
* Track content additions over time
* Calculate release year statistics using NumPy
* Export analytics reports as CSV files
* Run the entire pipeline inside a Docker container

---

## Tech Stack

* Python 3.11
* Pandas
* NumPy
* Docker
* Git & GitHub

---

## Project Structure

```text
docker-netflix-analytics/
│
├── data/
│   └── netflix_titles.csv
│
├── output/
│   ├── content_type_summary.csv
│   ├── country_summary.csv
│   ├── genre_summary.csv
│   ├── yearly_content_summary.csv
│   └── release_year_statistics.csv
│
├── src/
│   └── analyze.py
│
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

---

## Dataset

Dataset Used:
Netflix Movies and TV Shows Dataset (Kaggle)

The dataset contains information such as:

* Title
* Content Type
* Director
* Country
* Release Year
* Date Added
* Rating
* Duration
* Genre

---


## Build Docker Image

```bash
docker build -t netflix-analyser .
```

---

## Run Docker Container

```bash
docker run netflix-analyser
```

---



## Generated Reports
All reports are stored in the output directory.

---

