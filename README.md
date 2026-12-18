# 🏏 IPL Intelligence — Data Analytics & Power BI Dashboard

An end-to-end IPL data analytics project exploring match results, team performance, player statistics, toss decisions, and season-wise trends using Python, Pandas, and Microsoft Power BI.

## 📌 Project Overview

IPL Intelligence transforms raw Indian Premier League (IPL) match data into meaningful insights through data processing, exploratory data analysis, and interactive visualizations.

The project uses historical IPL match and ball-by-ball delivery data to identify team performance patterns, analyze individual player contributions, and understand factors influencing match outcomes.

## 🎯 Project Objectives

- Analyze historical IPL match and ball-by-ball delivery data.
- Identify the most successful IPL teams.
- Explore top-performing batters and bowlers.
- Analyze toss decisions and their relationship with match results.
- Compare batting first versus chasing performance.
- Study season-wise trends and venue statistics.
- Build an interactive Power BI dashboard for data exploration.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| Power BI | Interactive dashboard and visualization |
| CSV | Structured datasets |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
IPL-Intelligence/
│
├── data/
│   └── processed/
│       ├── matches.csv
│       ├── deliveries.csv
│       └── analysis CSV files
│
├── dashboard/
│   └── dashboard.pbix
│
├── screenshots/
│   ├── overview.png
│   ├── team_analysis.png
│   ├── player_analysis.png
│   ├── toss_match_analysis.png
│   └── season_analysis.png
│
├── build_dataset.py
├── main_analysis.py
├── validate_dataset.py
├── other Python scripts
│
├── .gitignore
└── README.md
```

## 📊 Key Analytical Areas

### 1. Team Performance
- Overall team wins
- Season-wise team performance
- Team comparisons

### 2. Player Performance
- Top run scorers
- Leading wicket-takers
- Batting and bowling analysis
- Player performance across seasons

### 3. Toss & Match Analysis
- Toss-winning trends
- Toss decision analysis
- Chasing versus defending success
- Match outcome patterns

### 4. Season & Venue Analysis
- Season-wise match statistics
- Runs and wickets trends
- Venue-wise performance

## 🔍 Selected Project Insights

Based on the current analysis:

| Metric | Finding |
|---|---:|
| Total matches analyzed | 1,243 |
| Mumbai Indians wins | 157 |
| Chennai Super Kings wins | 148 |
| Virat Kohli runs | 9,346 |
| Rohit Sharma runs | 7,331 |
| Yuzvendra Chahal wickets | 233 |

*Statistics reflect the current dataset and analysis definitions.*

## 📈 Power BI Dashboard

The project includes an interactive Power BI dashboard with five dedicated analytical pages.

### Dashboard Pages

1. **IPL Overview** — Overall IPL statistics and key performance indicators.
2. **Team Analysis** — Team wins, performance comparisons, and season-wise trends.
3. **Player Analysis** — Individual batting and bowling performance.
4. **Toss & Match Analysis** — Toss decisions, match outcomes, and chasing versus defending trends.
5. **Season Analysis** — Season-wise trends and performance comparisons.

### Dashboard Screenshots

The Power BI dashboard consists of five analytical pages:

1. IPL Overview
2. Team Analysis
3. Player Analysis
4. Toss & Match Analysis
5. Season Analysis

The complete interactive dashboard is available here:

[Download IPL Intelligence Power BI Dashboard](dashboard/dashboard.pbix)

## ⚙️ How to Run the Project

### Prerequisites
- Python 3.x
- Pandas
- Microsoft Power BI Desktop (for the dashboard)

### 1. Clone the repository

```bash
git clone https://github.com/saanvisah99-sketch/IPL-Intelligence.git
cd IPL-Intelligence
```

### 2. Install dependencies

```bash
pip install pandas
```

### 3. Build the datasets

Ensure the original IPL JSON dataset is available locally in `data/raw/`.

```bash
python build_dataset.py
```

### 4. Run the analysis

```bash
python main_analysis.py
```

### 5. Explore the dashboard

Open `dashboard/dashboard.pbix` using Microsoft Power BI Desktop.

## 📁 Dataset

The project uses historical IPL match and ball-by-ball delivery data stored in JSON format.

Raw JSON files are excluded from this repository to keep it lightweight. Processed datasets and analytical outputs are included.

Please refer to the original dataset's license and attribution requirements before redistributing its contents.

## 🚀 Future Enhancements

- Advanced player performance comparisons
- Predictive analysis for match outcomes
- Player and team performance forecasting
- More interactive dashboard features
- Advanced statistical analysis

## 👩‍💻 Author

**Saanvi Sah**

BTech — Artificial Intelligence

Interested in Data Analytics, Artificial Intelligence, and building data-driven applications.

[GitHub](https://github.com/saanvisah99-sketch)

---

⭐ If you find this project interesting, feel free to explore the repository!
