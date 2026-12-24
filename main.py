from datetime import datetime
from app.git_client import GitClient
from app.generator import generate_commits


def main():
    git = GitClient(repo_url="git@github.com:AlikOsta/TestGitActivity.git")

    if not git.check_git():
        print("Git не установлен!")
        return

    git.connect()

    if not git.check_connection():
        print("GitHub: ошибка подключения")
        return

    git.create_activity_dir()


    commits = generate_commits(
        days=2,
        min_commits=1,
        max_commits=2,
        variability=True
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