from pathlib import Path
from urllib.request import urlretrieve

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


DATA_URL = "https://python3.info/_static/aatc-mission-exp12.xlsx"
DATA_FILE = Path(__file__).with_name(".cache") / "aatc-mission-exp12.xlsx"
ACTIVITY_THRESHOLD_LUX = 10.0
COLUMNS = [
    "datetime",
    "date",
    "time",
    "device",
    "location",
    "type",
    "value",
    "unit",
]


def download_workbook(url: str = DATA_URL, destination: Path = DATA_FILE) -> Path:
    """Download the sensor workbook if it is not already cached.

    Args:
        url: URL of the source workbook.
        destination: Local workbook cache path.

    Returns:
        Path to the downloaded or cached workbook.

    Raises:
        URLError: If the workbook cannot be downloaded.

    Example:
        >>> from pathlib import Path
        >>> path = download_workbook(destination=Path("/tmp/sensors.xlsx"))
        >>> path.exists()
        True
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        urlretrieve(url, destination)
    return destination


def load_luminance(workbook: Path) -> pd.DataFrame:
    """Load luminance measurements and normalize their timestamps.

    Args:
        workbook: Path to the sensor workbook.

    Returns:
        DataFrame with valid numeric luminance measurements and timezone-naive
        timestamps.

    Raises:
        ValueError: If the workbook contains no valid luminance rows.
    """
    luminance = (
        pd.read_excel(
            workbook,
            sheet_name="Luminance",
            header=1,
            names=COLUMNS,
        )
        .dropna(subset=["datetime", "value"])
        .assign(
            datetime=lambda frame: pd.to_datetime(frame["datetime"], utc=True),
            value=lambda frame: pd.to_numeric(frame["value"], errors="coerce"),
        )
        .dropna(subset=["value", "datetime"])
    )
    luminance["datetime"] = luminance["datetime"].dt.tz_convert(None)

    if luminance.empty:
        raise ValueError("The luminance sheet contains no valid measurements")
    return luminance


def hourly_activity(luminance: pd.DataFrame) -> pd.DataFrame:
    """Aggregate sensor readings into hourly activity values.

    Args:
        luminance: DataFrame returned by :func:`load_luminance`.

    Returns:
        DataFrame indexed by hour with mean illuminance, active/inactive state,
        and whether that hour has measurements.

    Raises:
        ValueError: If luminance is empty.
    """
    if luminance.empty:
        raise ValueError("Cannot aggregate an empty luminance DataFrame")

    hourly = (
        luminance.set_index("datetime")["value"]
        .resample("h")
        .agg(["mean", "count"])
        .rename(columns={"mean": "luminance", "count": "measurements"})
        .assign(
            active=lambda frame: frame["luminance"].ge(ACTIVITY_THRESHOLD_LUX),
            date=lambda frame: frame.index.normalize(),
            hour=lambda frame: frame.index.hour,
        )
    )
    hourly["active"] = hourly["active"].where(hourly["measurements"].gt(0), np.nan)
    return hourly


def create_actinogram(hourly: pd.DataFrame, output: Path) -> None:
    """Create a day-by-hour actinogram heatmap using binned luminance levels.

    Args:
        hourly: Hourly activity data from :func:`hourly_activity`.
        output: Destination image path.

    Returns:
        None.
    """
    matrix = hourly.pivot(index="date", columns="hour", values="luminance")
    matrix = matrix.reindex(columns=range(24))

    maximum = float(matrix.max().max())
    if not np.isfinite(maximum) or maximum <= 0:
        maximum = 1.0

    bin_count = 10
    bounds = np.linspace(0, maximum, bin_count + 1)
    colors = plt.cm.YlOrBr(np.linspace(0.12, 1.0, bin_count))
    colors = np.vstack(([0.74, 0.74, 0.74, 1.0], colors))
    cmap = matplotlib.colors.ListedColormap(colors)

    plotted = np.full(matrix.shape, -1.0, dtype=float)
    for row, _date in enumerate(matrix.index):
        for hour in range(24):
            value = matrix.iloc[row, hour]
            if pd.isna(value):
                continue
            bin_index = int(np.digitize(value, bounds[1:], right=True))
            plotted[row, hour] = bin_index

    norm = matplotlib.colors.BoundaryNorm(
        np.arange(-1.5, bin_count + 0.5, 1),
        cmap.N,
    )

    fig, ax = plt.subplots(figsize=(14, max(4, len(matrix) * 0.38)))
    ax.imshow(plotted, aspect="auto", cmap=cmap, norm=norm)
    ax.set_xticks(np.arange(24))
    ax.set_xticklabels([f"{hour:02d}" for hour in range(24)])
    ax.set_yticks(np.arange(len(matrix)))
    ax.set_yticklabels([date.strftime("%Y-%m-%d") for date in matrix.index])
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Date")
    ax.set_title(f"Actinogram - luminance intensity (0-{maximum:.0f} lux)")
    ax.set_xticks(np.arange(-0.5, 24, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(matrix), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.0)
    ax.tick_params(which="minor", bottom=False, left=False)

    colorbar = fig.colorbar(
        matplotlib.cm.ScalarMappable(
            norm=matplotlib.colors.Normalize(vmin=0, vmax=maximum),
            cmap=plt.cm.YlOrBr,
        ),
        ax=ax,
        fraction=0.025,
        pad=0.02,
    )
    colorbar.set_label("Luminance (lux)")
    colorbar.set_ticks(bounds)
    colorbar.set_ticklabels([f"{value:.0f}" for value in bounds])

    fig.tight_layout()
    fig.savefig(output, dpi=150, bbox_inches="tight")
    plt.close(fig)


def create_daily_activity(hourly: pd.DataFrame, output: Path) -> None:
    """Create a luminance activity chart for each day.

    Args:
        hourly: Hourly activity data from :func:`hourly_activity`.
        output: Destination image path.

    Returns:
        None.
    """
    dates = list(hourly["date"].drop_duplicates())
    fig, axes = plt.subplots(
        len(dates),
        1,
        figsize=(14, 2.8 * len(dates)),
        sharex=True,
        squeeze=False,
    )

    for ax, date in zip(axes[:, 0], dates):
        daily = hourly.loc[hourly["date"].eq(date)]
        daily = daily.reindex(pd.date_range(date, periods=24, freq="h"))
        ax.plot(daily.index.hour, daily["luminance"], marker="o", color="#2f5597")
        ax.axhline(ACTIVITY_THRESHOLD_LUX, color="#e76f51", linestyle="--", label="Activity threshold")
        ax.fill_between(
            daily.index.hour,
            0,
            daily["luminance"].fillna(0),
            where=daily["active"].fillna(False).to_numpy(),
            color="#ffb000",
            alpha=0.35,
        )
        ax.set_title(date.strftime("%Y-%m-%d"))
        ax.set_ylabel("Lux")
        ax.set_ylim(bottom=0)
        ax.grid(alpha=0.25)

    axes[-1, 0].set_xlabel("Hour of day")
    axes[-1, 0].set_xticks(range(24))
    axes[0, 0].legend(loc="upper right")
    fig.suptitle("Luminance activity by day", y=1.01)
    fig.tight_layout()
    fig.savefig(output, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Download sensor data, analyze luminance, and save both requested plots."""
    workbook = download_workbook()
    luminance = load_luminance(workbook)
    hourly = hourly_activity(luminance)
    output_directory = Path(__file__).parent
    create_actinogram(hourly, output_directory / "actinogram.png")
    create_daily_activity(hourly, output_directory / "activity-by-day.png")

    print(f"Processed {len(luminance):,} luminance measurements")
    print(f"Saved: {output_directory / 'actinogram.png'}")
    print(f"Saved: {output_directory / 'activity-by-day.png'}")


if __name__ == "__main__":
    main()