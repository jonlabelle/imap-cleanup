from datetime import date
from pathlib import Path
from typing import Self

import pytest
from pytest import CaptureFixture, MonkeyPatch

from imap_cleanup import cli
from imap_cleanup.cli import build_parser, load_environment
from imap_cleanup.imap_client import ConnectionConfig, DeletionOptions, ImapCleanupError

_CONNECTION_ARGS = [
    "--host",
    "imap.example.com",
    "--username",
    "user@example.com",
    "--password",
    "secret",
]


class _FixedDate(date):
    @classmethod
    def today(cls) -> Self:
        return cls(2026, 12, 21)


def test_load_environment_reads_dotenv_from_current_directory(
    tmp_path: Path,
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("IMAP_CLEANUP_HOST", raising=False)
    monkeypatch.delenv("IMAP_CLEANUP_PORT", raising=False)
    monkeypatch.delenv("IMAP_CLEANUP_USERNAME", raising=False)
    monkeypatch.delenv("IMAP_CLEANUP_PASSWORD", raising=False)
    tmp_path.joinpath(".env").write_text(
        "\n".join(
            [
                "IMAP_CLEANUP_HOST=imap.example.com",
                "IMAP_CLEANUP_PORT=1143",
                "IMAP_CLEANUP_USERNAME=user@example.com",
                "IMAP_CLEANUP_PASSWORD=app-password",
            ]
        ),
        encoding="utf-8",
    )

    load_environment()
    args = build_parser().parse_args(["folders"])

    assert args.host == "imap.example.com"
    assert args.port == 1143
    assert args.username == "user@example.com"
    assert args.password == "app-password"


def test_load_environment_does_not_override_existing_environment(
    tmp_path: Path,
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("IMAP_CLEANUP_HOST", "imap.from-shell.example.com")
    tmp_path.joinpath(".env").write_text(
        "IMAP_CLEANUP_HOST=imap.from-dotenv.example.com\n",
        encoding="utf-8",
    )

    load_environment()
    args = build_parser().parse_args(["folders"])

    assert args.host == "imap.from-shell.example.com"


def test_command_line_flags_override_dotenv_defaults(
    tmp_path: Path,
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("IMAP_CLEANUP_HOST", raising=False)
    tmp_path.joinpath(".env").write_text(
        "IMAP_CLEANUP_HOST=imap.from-dotenv.example.com\n",
        encoding="utf-8",
    )

    load_environment()
    args = build_parser().parse_args(["folders", "--host", "imap.from-flag.example.com"])

    assert args.host == "imap.from-flag.example.com"


def test_delete_command_parses_selectors() -> None:
    args = build_parser().parse_args(
        [
            "delete",
            "--host",
            "imap.example.com",
            "--username",
            "user@example.com",
            "--password",
            "secret",
            "--mailbox",
            "Archive",
            "--before",
            "2026-01-01",
            "--larger-than",
            "25MiB",
            "--limit",
            "10",
            "--sample-limit",
            "3",
            "--execute",
            "--skip-trash",
        ]
    )

    assert args.command == "delete"
    assert args.mailbox == "Archive"
    assert args.before.isoformat() == "2026-01-01"
    assert args.larger_than == 25 * 1024 * 1024
    assert args.limit == 10
    assert args.sample_limit == 3
    assert args.execute is True
    assert args.skip_trash is True


def test_delete_folder_command_parses_execution_flags() -> None:
    args = build_parser().parse_args(
        [
            "delete-folder",
            "--host",
            "imap.example.com",
            "--username",
            "user@example.com",
            "--password",
            "secret",
            "--mailbox",
            "Old Projects",
            "--execute",
            "--skip-trash",
            "--recursive",
            "--sample-limit",
            "4",
            "--format",
            "json",
        ]
    )

    assert args.command == "delete-folder"
    assert args.mailbox == "Old Projects"
    assert args.execute is True
    assert args.skip_trash is True
    assert args.recursive is True
    assert args.sample_limit == 4
    assert args.format == "json"


def test_delete_command_parses_uid_selector() -> None:
    args = build_parser().parse_args(
        [
            "delete",
            "--host",
            "imap.example.com",
            "--username",
            "user@example.com",
            "--password",
            "secret",
            "--mailbox",
            "Archive",
            "--uid",
            "101",
            "--uid",
            "202",
            "--execute",
            "--format",
            "json",
        ]
    )

    assert args.command == "delete"
    assert args.uids == [101, 202]
    assert args.execute is True
    assert args.format == "json"


@pytest.mark.parametrize(
    "command",
    [
        ["delete", "--mailbox", "Archive", "--all"],
        ["delete-folder", "--mailbox", "Archive"],
    ],
)
def test_skip_trash_requires_execute(
    command: list[str],
    capsys: CaptureFixture[str],
) -> None:
    exit_code = cli.main([*command[:1], *_CONNECTION_ARGS, *command[1:], "--skip-trash"])

    assert exit_code == 2
    assert "--skip-trash requires --execute" in capsys.readouterr().err


def test_delete_older_than_searches_before_cutoff_date(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "date", _FixedDate)
    captured: list[DeletionOptions] = []

    def fake_build_deletion_report(_config: ConnectionConfig, options: DeletionOptions) -> None:
        captured.append(options)
        raise ImapCleanupError("stop")

    monkeypatch.setattr(cli, "build_deletion_report", fake_build_deletion_report)

    exit_code = cli.main(
        ["delete", *_CONNECTION_ARGS, "--mailbox", "Archive", "--older-than", "30"]
    )

    assert exit_code == 1
    assert captured[0].before == date(2026, 11, 21)


@pytest.mark.parametrize(
    ("extra_args", "message"),
    [
        (["--before", "2026-01-01"], "--older-than cannot be combined with --before"),
        (["--all"], "--all cannot be combined with --before, --since, or --older-than"),
        (["--uid", "101"], "--uid cannot be combined with"),
        (
            ["--since", "2026-11-21"],
            "--since must be earlier than the --older-than date (2026-11-21)",
        ),
    ],
)
def test_delete_older_than_rejects_invalid_combinations(
    monkeypatch: MonkeyPatch,
    capsys: CaptureFixture[str],
    extra_args: list[str],
    message: str,
) -> None:
    monkeypatch.setattr(cli, "date", _FixedDate)

    exit_code = cli.main(
        ["delete", *_CONNECTION_ARGS, "--mailbox", "Archive", "--older-than", "30", *extra_args]
    )

    assert exit_code == 2
    assert message in capsys.readouterr().err


def test_delete_older_than_rejects_out_of_range_days(capsys: CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        build_parser().parse_args(
            ["delete", "--mailbox", "Archive", "--older-than", "999999999999"]
        )

    assert exc_info.value.code == 2
    assert "number of days is out of range" in capsys.readouterr().err
