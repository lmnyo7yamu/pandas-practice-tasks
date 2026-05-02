import pandas as pd


df = pd.read_csv('students_dirty.csv')

print(df.head(10))
print(f"Shape: {df.shape}")
print(df.dtypes)
print(df.describe())
print(df.isnull().sum())

names = df['Name']
df_subset = df[['Name', 'Grade']]
first_five = df.iloc[:5]
ny_students = df.loc[df['City'] == 'New York']
high_grades = df[df['Grade'] > 85]
young_passed = df[(df['Passed']) & (df['Age'] < 18)]


print(df.isnull().sum())

df.dropna(subset=['Name', 'City'], inplace=True)
mean_grade = df['Grade'].mean()
df['Grade'] = df['Grade'].fillna(mean_grade)
df.drop_duplicates(inplace=True)
df.loc[(df['Grade'] < 0) | (df['Grade'] > 100), 'Grade'] = mean_grade
df['Exam_Date'] = pd.to_datetime(df['Exam_Date'], errors='coerce')
print(df.info())


def categorize_grade(grade):
    if grade > 85:
        return "High"
    elif 70 <= grade <= 85:
        return "Medium"
    else:
        return "Low"


df['Grade_Category'] = df['Grade'].apply(categorize_grade)
df['Grade'] = df['Grade'].round()
df.sort_values(by='Grade', ascending=False, inplace=True)
df.reset_index(drop=True, inplace=True)
df['Age_in_2026'] = df['Age'] + 1
city_avg = df.groupby('City')['Grade'].mean()
print(city_avg)
category_counts = df['Grade_Category'].value_counts()
print(category_counts)
city_max = df.groupby('City')['Grade'].max()
print(city_max)
