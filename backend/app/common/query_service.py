from sqlalchemy import text
 
 
def paginated_query(
    connection,
    table_name,
    search,
    sort,
    page,
    size,
    search_columns,
    sortable_columns
):
 
    offset = (page - 1) * size
 
    order_by = sortable_columns.get(
        sort,
        "id"
    )
 
    search_clause = " or ".join(
        [
            f"{column} ilike '%' || :search || '%'"
            for column in search_columns
        ]
    )
 
    count_result = connection.execute(
        text(f"""
            select count(*)
            from {table_name}
            where
            (
                :search is null
                or {search_clause}
            )
        """),
        {
            "search": search
        }
    )
 
    total = count_result.scalar()
 
    return total, offset, order_by