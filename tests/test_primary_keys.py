from ukrdc_sqla.ukrdc import RRDataDefinition


def test_rr_data_definition_primary_key():
    mapper = RRDataDefinition.__mapper__
    keys = [mapper.get_property_by_column(col).key for col in mapper.primary_key]
    assert keys == ["table_name", "field_name"]
