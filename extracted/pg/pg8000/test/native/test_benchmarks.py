import pytest


@pytest.mark.parametrize(
    "txt",
    (
        ("int2", "cast(id / 100 as int2)"),
        "cast(id as int4)",
        "cast(id * 100 as int8)",
        "(id % 2) = 0",
        "N'Static text string'",
        "cast(id / 100 as float4)",
        "cast(id / 100 as float8)",
        "cast(id / 100 as numeric)",
        "timestamp '2001-09-28'",
    ),
)
def test_round_trips(con, benchmark, txt):
    def torun():
        query = f"""SELECT {txt} AS column1, {txt} AS column2, {txt} AS column3,
            {txt} AS column4, {txt} AS column5, {txt} AS column6, {txt} AS column7
            FROM (SELECT generate_series(1, 10000) AS id) AS tbl"""
        con.run(query)

    benchmark(torun)
