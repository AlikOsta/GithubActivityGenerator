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

    git.connect()

    if not git.check_connection():
        logger.error("GitHub: ошибка подключения")
        return

    git.create_activity_dir()

    commits = generate_commits(
        days=int(data["days"]),
        min_commits=int(data["min_commits"]),
        max_commits=int(data["max_commits"]),
        variability=bool(data["variability"]),
    )

    commit_number = 0
    for commit_date in commits:
        commit_number += 1
        git.add_activity(commit_number, commit_date)
        git.add()
        git.commit(
            message=f"Add commit - {commit_number}",
            commit_date=commit_date,
        )

    logger.info("Коммит успешно создан!")
    git.push()
    logger.info("GitHub: изменения успешно отправлены!")

if __name__ == "__main__":
    main()