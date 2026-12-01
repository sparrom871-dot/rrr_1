from click.testing import CliRunner

from rrr_1.scripts.rrr_1_script import rrr_1_cli


# 測試 CLI 平均數計算
def test_cli_mean():
    result = CliRunner().invoke(
        rrr_1_cli,
        ["--values", "1", "--values", "2", "--values", "3"],
    )

    assert result.exit_code == 0
    assert "Mean: 2.00" in result.output


# 測試原本的文字輸出功能
def test_cli_message():
    result = CliRunner().invoke(
        rrr_1_cli,
        ["--message", "testing"],
    )

    assert result.exit_code == 0
    assert "Hello world!: testing" in result.output


# 測試未提供參數的情況
def test_cli_no_input():
    result = CliRunner().invoke(rrr_1_cli, [])

    assert result.exit_code == 0
    assert "Please provide --message or --values." in result.output
