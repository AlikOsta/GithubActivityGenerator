from app.generator import generate_commits


def main():
    commits = generate_commits(
        days=7,
        min_commits=1,
        max_commits=5,
        variability=True
    )

    for commit in commits:
        print(commit.strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    main()