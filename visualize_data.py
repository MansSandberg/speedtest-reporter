import pandas as pd
import matplotlib.pyplot as plt

def plot_speed_data(filename='<path-to-folder>/speed_log.csv'):
    df = pd.read_csv(filename, names=['timestamp', 'download', 'upload', 'ping'])
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df.set_index('timestamp', inplace=True)

    plt.figure(figsize=(14, 7))

    plt.subplot(3, 1, 1)
    plt.plot(df.index, df['download'], label='Download Speed')
    plt.title('Download Speed Over Time')
    plt.ylabel('Speed (bps)')
    plt.legend()

    plt.subplot(3, 1, 2)
    plt.plot(df.index, df['upload'], label='Upload Speed', color='orange')
    plt.title('Upload Speed Over Time')
    plt.ylabel('Speed (bps)')
    plt.legend()

    plt.subplot(3, 1, 3)
    plt.plot(df.index, df['ping'], label='Ping', color='green')
    plt.title('Ping Over Time')
    plt.ylabel('Ping (ms)')
    plt.legend()

    plt.tight_layout()
    plt.show()
    plt.savefig('<path-to-folder>/graf.png')

if __name__ == "__main__":
    plot_speed_data()
