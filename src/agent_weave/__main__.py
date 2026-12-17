from .core import health_check


if __name__ == "__main__":
    report = health_check()
    print(f"{report.service}: {report.status} ({report.checked_at})")
