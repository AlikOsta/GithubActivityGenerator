from datetime import date, datetime, timedelta
from random import randint, uniform


def generate_dates(days: int) -> list[date]:
    """Генерирует список дат за указанный период."""

    today = date.today()

    return [
        today - timedelta(days=offset)
        for offset in range(days)
    ]


def generate_commit_times(count: int) -> list[datetime]:
    """Генерирует случайное время для коммитов в течение дня."""

    times = []

    for _ in range(count):
        hour = randint(8, 22)
        minute = randint(0, 59)
        second = randint(0, 59)
        times.append(
            datetime.now().replace(
                hour=hour,
                minute=minute,
                second=second,
                microsecond=0
            )
        )

    return sorted(times)



def generate_commits(days: int, min_commits: int, max_commits: int, variability: bool = True) -> list[datetime]:
    """Генерирует расписание коммитов."""

    commits = []

    for current_date in generate_dates(days):
        if variability:
            count = randint(min_commits, max_commits)
        else:
            count = min_commits

        times = generate_commit_times(count)

        for commit_time in times:
            commits.append(
                datetime.combine(
                    current_date,
                    commit_time.time()
                )
            )

    return sorted(commits)