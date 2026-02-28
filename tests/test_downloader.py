from pathlib import Path
from unittest.mock import MagicMock, patch

from py_dm.models import DownloadTask


def test_task_extracts_filename_from_url():
    task = DownloadTask(url="https://example.com/file.zip", destination=Path("/tmp"))
    assert task.file_name == "file.zip"
    assert task.destination == Path("/tmp/file.zip")


def test_task_strips_query_params_from_filename():
    task = DownloadTask(
        url="https://example.com/archive.tar.gz?token=abc", destination=Path("/tmp")
    )
    assert task.file_name == "archive.tar.gz"


@patch("py_dm.downloader.requests.get")
def test_download_writes_file(mock_get, tmp_path):
    fake_response = MagicMock()
    fake_response.headers = {"Content-Length": "12"}
    fake_response.iter_content.return_value = [b"hello ", b"world!"]
    fake_response.raise_for_status = MagicMock()
    mock_get.return_value = fake_response

    task = DownloadTask(url="https://example.com/hello.txt", destination=tmp_path)
    
    from py_dm.downloader import download
    download(task)

    assert task.destination.read_text() == "hello world!"
