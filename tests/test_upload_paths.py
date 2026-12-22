"""storeAs() keeps every file inside the folder it was given, whatever name the client sent."""

import pytest

from venom_validator.files import UploadedFile


@pytest.mark.parametrize("name", ["../escaped.txt", "../../app/routes.py", "nested/../../escaped.txt", "..\\escaped.txt"])
def test_a_name_that_climbs_out_of_the_folder_is_refused(tmp_path, name):
    folder = tmp_path / "uploads"
    upload = UploadedFile(name, b"hello")

    with pytest.raises(ValueError, match="outside"):
        upload.storeAs(folder, upload.getClientOriginalName())
    assert not (tmp_path / "escaped.txt").exists()


def test_an_absolute_name_is_refused(tmp_path):
    target = tmp_path / "elsewhere" / "owned.txt"
    upload = UploadedFile(str(target), b"hello")

    with pytest.raises(ValueError, match="outside"):
        upload.storeAs(tmp_path / "uploads", str(target))
    assert not target.exists()


def test_ordinary_names_and_subfolders_still_store(tmp_path):
    upload = UploadedFile("avatar.png", b"hello")

    stored = upload.storeAs(tmp_path / "uploads", "users/7/avatar.png")

    assert (tmp_path / "uploads" / "users" / "7" / "avatar.png").read_bytes() == b"hello"
    assert stored.endswith("avatar.png")
    assert upload.store(tmp_path / "uploads").startswith(str(tmp_path / "uploads"))
