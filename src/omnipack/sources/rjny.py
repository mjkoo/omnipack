"""Fetch RJNY's per-app catalog files from a snapshot of its main branch.

RJNY keeps one JSON object per app under the configured directory (`src/apps`).
They are read from one archive of the configured branch, so every record comes
from the same commit. Entries carry `meta` flags (`includeInStandard`,
`includeInDualScreen`, `excludeFromExport`, `nameOverride`, `urlOverride`).
The export flags decide whether an entry is kept and its build kind, never
which packs it reaches. `additionalSettings` is an object on this source (a
JSON string in the rendered Obtainium export).
"""

from __future__ import annotations

import io
import json
import tarfile
from collections.abc import Mapping
from pathlib import PurePosixPath

from omnipack.model import App, Source
from omnipack.sources.common import HttpGetter, SourceError, normalize_record


def fetch(http: HttpGetter, config: Mapping[str, object]) -> list[App]:
    """Return RJNY's applications, normalized.

    An entry excluded from export, or marked out of both exports, is dropped.
    One in the dual-screen export alone is a dual-screen build; every other
    kept entry is a baseline build.
    """
    try:
        repo, branch, path = (config.get(key) for key in ("repo", "branch", "path"))
        if not (
            isinstance(repo, str)
            and isinstance(branch, str)
            and isinstance(path, str)
            and all(value.strip() for value in (repo, branch, path))
        ):
            raise SourceError("rjny", "configured location is empty")
        url = f"https://codeload.github.com/{repo}/tar.gz/refs/heads/{branch}"
        records = _app_records(http.get(url).body, path.strip("/"))
        result: list[App] = []
        for record in records:
            if not isinstance(record, dict):
                raise TypeError("catalog entry must be an object")
            meta = record.get("meta", {})
            if not isinstance(meta, dict):
                raise TypeError("entry meta must be an object")
            standard = meta.get("includeInStandard") is not False
            dual = meta.get("includeInDualScreen") is not False
            if meta.get("excludeFromExport") is True or not (standard or dual):
                continue
            result.append(
                normalize_record(
                    record,
                    source=Source.RJNY,
                    dual_screen=not standard,
                    origin="rjny-catalog",
                )
            )
        return result
    except SourceError:
        raise
    except Exception as error:
        raise SourceError("rjny", str(error)) from error


def _app_records(archive: bytes, directory: str) -> list[object]:
    """Read every `*.json` file directly inside `directory` of a branch
    archive, in file-name order.

    The archive nests the tree under one top-level folder. A directory with
    no app files fails rather than reading as an empty catalog, so a moved or
    renamed directory cannot silently drop every RJNY app.
    """
    found: dict[str, bytes] = {}
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        for member in tar:
            parts = PurePosixPath(member.name).parts
            if (
                member.isfile()
                and len(parts) >= 2
                and str(PurePosixPath(*parts[1:-1])) == directory
                and parts[-1].endswith(".json")
            ):
                handle = tar.extractfile(member)
                if handle is not None:
                    found[parts[-1]] = handle.read()
    if not found:
        raise ValueError(f"no app files under {directory}")
    return [json.loads(found[name]) for name in sorted(found)]
