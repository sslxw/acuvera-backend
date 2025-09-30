from app.analytics import _store
from app.schemas import ExportBlob


def export_json():
    return {"data": _store}


def import_json(blob: ExportBlob):
    data = blob.data
    if not isinstance(data, dict) or "predictions" not in data:
        raise ValueError("Invalid export blob")
    _store.clear()
    _store.update(data)
