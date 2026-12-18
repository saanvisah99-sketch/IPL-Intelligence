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
│   ├── raw/                 # Original IPL JSON data (excluded from GitHub)
│   └── processed/           # Cleaned datasets and analysis outputs
│
├── dashboard/
│   ├── dashboard.pbix
│   └── screenshots/
│       ├── overview.png
│       ├── team_analysis.png
│       ├── player_analysis.png
│       ├── toss_match_analysis.png
│       └── season_analysis.png
│
├── build_dataset.py
├── main_analysis.py
├── validate_dataset.py
├── check_outcomes.py
├── count_matches.py
├── explore_match.py
├── inspect_data.py
├── inspect_data_issues.py
├── inspect_outcomes.py
├── inspect_team_wins.py
├── inspect_tied_match.py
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

An interactive Power BI dashboard featuring five dedicated pages for exploring IPL statistics and performance trends.

### 1. IPL Overview

A high-level overview of IPL statistics and key performance indicators.

![IPL Overview](dashboard/screenshots/overview.png)

### 2. Team Analysis

Exploring team performance, overall wins, and season-wise comparisons.

![Team Analysis](dashboard/screenshots/team_analysis.png)

### 3. Player Analysis

Analyzing individual player contributions, batting performance, and bowling statistics.

![Player Analysis](dashboard/screenshots/player_analysis.png)

### 4. Toss & Match Analysis

Understanding toss decisions, match outcomes, and chasing versus defending trends.

![Toss & Match Analysis](dashboard/screenshots/toss_match_analysis.png)

### 5. Season Analysis

Exploring season-wise trends and changes in IPL performance over time.

![Season Analysis](dashboard/screenshots/season_analysis.png)

**Explore the complete interactive dashboard:** [Download Power BI Dashboard](dashboard/dashboard.pbix)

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
