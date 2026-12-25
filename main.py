from datetime import datetime
from app.git_client import GitClient
from app.generator import generate_commits
from app.config import get_config
from logger_config import logger


def main():

    data = get_config()

    logger.info(data["repo_link"])

    git = GitClient(data["repo_link"])

    if not git.check_git():
        print("Git не установлен!")
        return

    git.connect()

    if not git.check_connection():
        print("GitHub: ошибка подключения")
        return

    git.create_activity_dir()

    commits = generate_commits(
        days=int(data["days"]),
        min_commits=int(data["min_commits"]),
        max_commits=int(data["max_commits"]),
        variability=bool(data["variability"]),
    )

    n = 0
    for commit_date in commits:
        n += 1
        git.add_activity(n, commit_date)
        git.add()
        git.commit(
            message=f"Test commit - {n}",
            commit_date=commit_date
        )

    print("Коммит успешно создан!")
    git.push()
    print("GitHub: изменения успешно отправлены!")

if __name__ == "__main__":
    main()