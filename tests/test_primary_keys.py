from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from ukrdc_sqla.ukrdc import RRDataDefinition


def test_rr_data_definition_stores_rows_without_unique_upload_key():
    table = RRDataDefinition.__table__
    engine = create_engine("sqlite://").execution_options(
        schema_translate_map={table.schema: None}
    )
    table.create(engine)
    with Session(engine) as session:
        session.add_all(
            [
                RRDataDefinition(upload_key=None, table_name="T1", field_name="F1"),
                RRDataDefinition(upload_key=None, table_name="T1", field_name="F2"),
                RRDataDefinition(upload_key="K1", table_name="T2", field_name="F1"),
                RRDataDefinition(upload_key="K1", table_name="T2", field_name="F2"),
            ]
        )
        session.commit()
        assert session.query(RRDataDefinition).count() == 4
