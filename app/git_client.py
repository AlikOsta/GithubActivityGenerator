
import os
import subprocess
from pathlib import Path
from datetime import datetime
from logger_config import logger


class GitClient:
    """Клиент для работы с Git-репозиторием."""

    def __init__(self, repo_url: str):
        self.repo_url = repo_url
        self.repo_path = Path.cwd()
        self.activity_path = None

    def _run(self, *args: str) -> subprocess.CompletedProcess:
        """Выполняет Git-команду в текущей директории."""
        logger.info('Выполняет Git-команду в текущей директории.')
        return subprocess.run(["git", *args], cwd=self.repo_path, capture_output=True, text=True)

    def check_git(self) -> bool:
        """Проверяет наличие Git в системе."""
        try:
            subprocess.run(["git", "--version"], capture_output=True, check=True)
            logger.info(f"Проверяет наличие Git в системе - {True}")
            return True
        except FileNotFoundError:
            logger.info(f"Проверяет наличие Git в системе - {False}")
            return False

    def check_repository(self) -> bool:
        """Проверяет, инициализирован ли Git в текущей директории."""
        result = self._run("rev-parse", "--is-inside-work-tree")
        logger.info(f"Проверяет наличие Git в системе - {result.returncode == 0}")
        return result.returncode == 0

    def init_repository(self) -> None:
        """Инициализирует Git-репозиторий."""
        result = self._run("init")
        logger.info(f"Инициализирует Git-репозиторий - {result}")
        if result.returncode != 0:
            logger.info(f"Инициализирует Git-репозиторий - ERROR {result.stderr.strip()}")
            raise RuntimeError(result.stderr.strip())

    def check_remote(self) -> bool:
        """Проверяет наличие origin и соответствие URL."""
        result = self._run("remote", "get-url", "origin")
        logger.info(f"Проверяет наличие origin и соответствие URL - {result}")
        if result.returncode != 0:
            return False
        return result.stdout.strip() == self.repo_url

    def connect(self) -> None:
        """Подключает удалённый GitHub-репозиторий."""
        if not self.check_repository():
            self.init_repository()
        result = self._run("remote", "get-url", "origin")
        logger.info(f"Подключает удалённый GitHub-репозиторий - {result}")
        if result.returncode != 0:
            self._run("remote", "add", "origin", self.repo_url)
            return
        current_url = result.stdout.strip()
        if current_url != self.repo_url:
            raise RuntimeError(f"Обнаружен другой удалённый репозиторий: {current_url}")

    def check_connection(self) -> bool:
        """Проверяет доступность удалённого репозитория."""
        result = self._run("ls-remote", "origin")
        logger.info(f"Проверяет доступность удалённого репозитория - {result}")
        return result.returncode == 0

    def create_activity_dir(self) -> Path:
        """Создаёт директорию activity, если она отсутствует."""
        self.activity_path = self.repo_path / "activity"
        self.activity_path.mkdir(exist_ok=True)
        return self.activity_path

    def add(self) -> None:
        """Добавляет файлы из activity в индекс Git."""
        if not self.activity_path.is_dir():
            raise FileNotFoundError(f"Директория не найдена: {self.activity_path}")
        result = self._run("add", "activity/")
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip())

    def commit(self, message: str, commit_date: datetime) -> None:
        """Создаёт коммит с указанной датой и временем."""
        commit_date = commit_date.strftime("%Y-%m-%dT%H:%M:%S")

        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = commit_date
        env["GIT_COMMITTER_DATE"] = commit_date

        result = subprocess.run(
            ["git", "commit", "-m", message],
            cwd=self.repo_path,
            env=env,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip())

    def add_activity(self, commit_number: int, commit_date: datetime) -> None:
        """Добавляет запись об активности в activity.txt."""

        if self.activity_path is None:
            self.activity_path = self.repo_path / "activity"
            self.activity_path.mkdir(exist_ok=True)

        file_path = self.activity_path / "activity.txt"

        with file_path.open("a", encoding="utf-8") as file:
            file.write(
                f"Commit #{commit_number} | "
                f"{commit_date:%Y-%m-%d %H:%M:%S}\n"
            )

    def push(self) -> None:
        """Отправляет локальные коммиты в GitHub."""
        result = self._run("push", "-u", "origin", "HEAD")
        if result.returncode != 0:
            raise RuntimeError(f"Ошибка отправки изменений в GitHub:\n{result.stderr.strip()}")
