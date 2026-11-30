# Преобразование документа MongoDB в Python-словарь
def serialize_bookmark(bookmark):
    return {
        "id": str(bookmark["_id"]),
        "url": bookmark["url"],
        "description": bookmark["description"],
        "tags": bookmark["tags"]
    }
