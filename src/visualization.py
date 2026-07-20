import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def plot_count(
    df,
    column,
    title
):

    values = df[column].fillna("Unknown").value_counts()


    plt.figure(figsize=(8,5))

    sns.barplot(
        x=values.values,
        y=values.index
    )

    plt.title(title)

    plt.show()



def plot_time_series(
    df,
    x,
    y,
    title
):

    plt.figure(figsize=(10,5))

    sns.lineplot(
        data=df,
        x=x,
        y=y,
        marker="o"
    )

    plt.title(title)

    plt.xticks(rotation=45)

    plt.show()



def plot_events(events, access):

    try:

        events = events.copy()

        events["observation_date"] = pd.to_datetime(
            events["observation_date"],
            errors="coerce"
        )

        events = events.dropna(subset=["observation_date"])

        plt.figure(figsize=(10,5))

        sns.lineplot(
            data=access,
            x="observation_date",
            y="value_numeric",
            marker="o"
        )

        for _, event in events.iterrows():

            plt.axvline(
                x=event["observation_date"],
                linestyle="--",
                alpha=0.5
            )

        plt.title("Major Events and Account Ownership")

        plt.show()

    except Exception as e:

        print(f"Visualization error: {e}")