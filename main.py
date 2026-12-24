from app.git_client import GitClient


def main():
    git = GitClient(repo_url="git@github.com:....")

    if not git.check_git():
        print("Git не установлен!")
        return

    git.connect()

    if git.check_connection():
        print("GitHub: подключение успешно")
    else:
        print("GitHub: нет доступа к репозиторию")


if __name__ == "__main__":
    main()