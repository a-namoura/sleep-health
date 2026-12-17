# Analysing Sleep Health and Lifestyle

A Python data analysis project I completed on DataCamp, exploring sleep duration, sleep quality and sleep disorders using lifestyle data from 374 individuals.

## What I explored

- The occupation with the lowest average sleep duration.
- The occupation with the lowest average sleep quality and whether it is the same occupation.
- The proportion of individuals with insomnia in each BMI category.

I used pandas to group the data by occupation and BMI category, calculate averages and compare the results. The answers are stored in `lowest_sleep_occ`, `lowest_sleep_quality_occ`, `same_occ` and `bmi_insomnia_ratios`.

## Running the project

Clone the repository and install the dependency:

```bash
git clone https://github.com/a-namoura/sleep-health.git
cd sleep-health
python -m pip install pandas
```

Download `sleep_health_data.csv` from the original DataCamp project and place it next to `sleep_health.py`.

```bash
python sleep_health.py
```

The script prints the four results. Insomnia ratios are rounded to two decimal places and represent proportions rather than percentages. The analysis identifies patterns in the data rather than causal relationships.

Based on a sleep health and lifestyle analysis project from [DataCamp](https://www.datacamp.com/).
