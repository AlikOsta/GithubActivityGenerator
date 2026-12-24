
import subprocess
from pathlib import Path


class GitClient:
    """Клиент для работы с Git-репозиторием."""

    def __init__(self, repo_url: str):
        self.repo_url = repo_url
        self.repo_path = Path.cwd()
        self.activity_path = None

    def _run(self, *args: str) -> subprocess.CompletedProcess:
        """Выполняет Git-команду в текущей директории."""
        return subprocess.run(["git", *args], cwd=self.repo_path, capture_output=True, text=True)

    def check_git(self) -> bool:
        """Проверяет наличие Git в системе."""
        try:
            subprocess.run(["git", "--version"], capture_output=True, check=True)
            return True
        except FileNotFoundError:
            return False

    def check_repository(self) -> bool:
        """Проверяет, инициализирован ли Git в текущей директории."""
        result = self._run("rev-parse", "--is-inside-work-tree")
        return result.returncode == 0

    def init_repository(self) -> None:
        """Инициализирует Git-репозиторий."""
        result = self._run("init")
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip())

    def check_remote(self) -> bool:
        """Проверяет наличие origin и соответствие URL."""
        result = self._run("remote", "get-url", "origin")
        if result.returncode != 0:
            return False
        return result.stdout.strip() == self.repo_url

    def connect(self) -> None:
        """Подключает удалённый GitHub-репозиторий."""
        if not self.check_repository():
            self.init_repository()
        result = self._run("remote", "get-url", "origin")
        if result.returncode != 0:
            self._run("remote", "add", "origin", self.repo_url)
            return
        current_url = result.stdout.strip()
        if current_url != self.repo_url:
            raise RuntimeError(f"Обнаружен другой удалённый репозиторий: {current_url}")

    def check_connection(self) -> bool:
        """Проверяет доступность удалённого репозитория."""
        result = self._run("ls-remote", "origin")
        return result.returncode == 0

    def create_activity_dir(self) -> Path:
        """Создаёт директорию activity, если она отсутствует."""
        activity_path = self.repo_path / "activity"
        activity_path.mkdir(exist_ok=True)
        self.activity_path = activity_path
        return self.activity_path

    def add(self) -> None:
        """Добавляет файлы из activity в индекс Git."""
        if not self.activity_path.is_dir():
            raise FileNotFoundError(f"Директория не найдена: {self.activity_path}")
        result = self._run("add", "activity/")
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip())
