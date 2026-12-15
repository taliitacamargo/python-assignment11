import plotly.express as px
import plotly.data as pldata

df = pldata.wind(return_type='pandas')

print(df.head(10))
print(df.tail(10))

df["strength"] = df["strength"].str.replace(r"[^0-9.]+", "-", regex=True)
df["strength"] = df["strength"].str.split("-").apply(
    lambda parts: sum(float(p) for p in parts if p) / len([p for p in parts if p])
)
print(df.dtypes)
print(df.head(10))

fig = px.scatter(df, x="strength", y="frequency", color="direction",
                 title="Wind Strength vs. Frequency by Direction",
                 labels={"strength": "Strength", "frequency": "Frequency"})
fig.write_html("wind.html", auto_open=True)
