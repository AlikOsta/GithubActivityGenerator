from rich.progress import Progress, TextColumn, BarColumn, TaskProgressColumn, TimeRemainingColumn, MofNCompleteColumn
from app.git_client import GitClient
from app.generator import generate_commits
from app.config import get_config
from logger_config import logger


def main():
    """Запуск проекта"""
    data = get_config()
    git = GitClient(data["repo_link"])

    if not git.check_git():
        logger.error("Git не установлен!")
        return
    try:
        git.connect()
    except Exception as e:
        logger.error(e)

    if not git.check_connection():
        logger.error("GitHub: ошибка подключения")
        return
    
    git.create_activity_dir()
    commits = generate_commits(
        days=int(data["days"]),
        min_commits=int(data["min_commits"]),
        max_commits=int(data["max_commits"]),
        variability=bool(data["variability"]),
        with_weekends=bool(data["with_weekends"]),
    )

    with Progress(
        TextColumn("[bold blue]{task.description:<25}"),
        BarColumn(),
        MofNCompleteColumn(),
        TaskProgressColumn(),
        TimeRemainingColumn(),
    ) as progress:
        commits_task = progress.add_task("Commits", total=len(commits),)
        for commit_number, commit_date in enumerate(commits, start=1):
            progress.update(commits_task, description=f"Commit: {commit_number}",)
            git.add_activity(commit_number, commit_date)
            git.add()
            git.commit(message=f"Add commit - {commit_number}", commit_date=commit_date,)
            progress.advance(commits_task)
        progress.update(commits_task, visible=False)

        try:
            git.push()
            logger.info("GitHub: изменения успешно отправлены!")
        except Exception as e:
            logger.error(e)

if __name__ == "__main__":
    main()