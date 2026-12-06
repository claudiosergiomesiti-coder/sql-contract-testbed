from fastapi import Query
 
 
def pagination_params(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    offset = (page - 1) * size
 
    return {
        "page": page,
        "size": size,
        "offset": offset,
        "search": search,
        "sort": sort
    }