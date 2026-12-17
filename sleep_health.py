# Start coding here
import pandas as pd

df = pd.read_csv("sleep_health_data.csv")

# Q1: Lowest average sleep duration
lowest_sleep_occ = df.groupby("Occupation")["Sleep Duration"].mean().idxmin()


# Q2: Lowest average sleep quality
lowest_sleep_quality_occ = df.groupby("Occupation")["Quality of Sleep"].mean().idxmin()

# Compare occupations
same_occ = bool(lowest_sleep_occ == lowest_sleep_quality_occ)


# Q3: Insomnia ratios by BMI category
bmi_insomnia_ratios = (
    df["Sleep Disorder"].eq("Insomnia")
    .groupby(df["BMI Category"])
    .mean()
    .round(2)
    .to_dict()
)

# Display results
print(lowest_sleep_occ)
print(lowest_sleep_quality_occ)
print(same_occ)
print(bmi_insomnia_ratios)
