import pandas as pd
import matplotlib.pyplot as plt

def analyze_trends(filename='<path-to-folder>/speed_log.csv'):
    df = pd.read_csv(filename, names=['timestamp', 'download', 'upload', 'ping'])
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['hour'] = df['timestamp'].dt.hour
    df['dayofweek'] = df['timestamp'].dt.dayofweek

    hourly_trends = df.groupby('hour').mean()
    daily_trends = df.groupby('dayofweek').mean()

    plt.figure(figsize=(14, 7))

    plt.subplot(2, 1, 1)
    plt.plot(hourly_trends.index, hourly_trends['download'], label='Download Speed')
    plt.plot(hourly_trends.index, hourly_trends['upload'], label='Upload Speed')
    plt.title('Average Speed by Hour of Day')
    plt.xlabel('Hour of Day')
    plt.ylabel('Speed (Mbps)')
    plt.legend()

    plt.subplot(2, 1, 2)
    plt.plot(daily_trends.index, daily_trends['download'], label='Download Speed')
    plt.plot(daily_trends.index, daily_trends['upload'], label='Upload Speed')
    plt.title('Average Speed by Day of Week')
    plt.xlabel('Day of Week')
    plt.ylabel('Speed (Mbps)')
    plt.xticks(ticks=range(7), labels=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
    plt.legend()

    plt.tight_layout()
    plt.show()
    plt.savefig('<path-to-folder>/trend.png')

if __name__ == "__main__":
    analyze_trends()
