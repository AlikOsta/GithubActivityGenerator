from datetime import date, datetime, timedelta
from random import randint


def generate_dates(days: int, with_weekends: bool) -> list[date]:
    """Генерирует список дат за указанный период."""
    today = date.today()
    dates = []
    for offset in range(days):
        current_date = today - timedelta(days=offset)
        if with_weekends and current_date.weekday() >= 5:
            continue
        dates.append(current_date)

    return dates

def generate_commit_times(count: int) -> list[datetime]:
    """Генерирует случайное время для коммитов в течение дня."""
    times = []
    for _ in range(count):
        hour = randint(8, 19)
        minute = randint(0, 59)
        second = randint(0, 59)
        times.append(
            datetime.now().replace(
                hour=hour,
                minute=minute,
                second=second,
                microsecond=0
            ))
    return sorted(times)


def generate_commits(days: int, min_commits: int, max_commits: int, variability: bool = True, with_weekends: bool = True) -> list[datetime]:
    """Генерирует расписание коммитов."""
    commits = []
    for current_date in generate_dates(days, with_weekends):
        if variability:
            count = randint(min_commits, max_commits)
        else:
            count = min_commits
        times = generate_commit_times(count)
        for commit_time in times:
            commits.append(datetime.combine(current_date, commit_time.time()))
    return sorted(commits)