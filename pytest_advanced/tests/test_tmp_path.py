def test_temp_file(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("hello")

    assert file.read_text() == "hello"


def test_temp_dir(tmp_path):
    d = tmp_path / "folder"
    d.mkdir()

    assert d.exists()


def test_multiple_files(tmp_path):
    for i in range(3):
        f = tmp_path / f"file{i}.txt"
        f.write_text("data")

    assert len(list(tmp_path.iterdir())) == 3