"""masterrecord non-unique indexes

Revision ID: c3f1a9e7b24d
Revises: 671a25b470d9
Create Date: 2026-12-02 12:25:00.000000

"""

import sqlalchemy as sa
from alembic import op

revision = "c3f1a9e7b24d"
down_revision = "671a25b470d9"
branch_labels = None
depends_on = None

TABLE = "masterrecord"
INDEXES = {
    "masterrecord_id_key": ["id"],
    "masterrecord_nationalid_key": ["nationalid", "nationalidtype"],
}


def _find_index(insp, name):
    return next((ix for ix in insp.get_indexes(TABLE) if ix["name"] == name), None)


def _make_non_unique(name, columns):
    insp = sa.inspect(op.get_bind())

    # "<table>_<col>_key" is Postgres's default name for a UNIQUE constraint,
    # so the uniqueness may live on a constraint rather than a unique index.
    if name in {uc["name"] for uc in insp.get_unique_constraints(TABLE)}:
        op.drop_constraint(name, TABLE, type_="unique")
    else:
        index = _find_index(insp, name)
        if index is not None:
            if not index["unique"]:
                return  # already non-unique, nothing to do
            op.drop_index(name, table_name=TABLE)

    op.create_index(name, TABLE, columns, unique=False)


def _make_unique(name, columns):
    insp = sa.inspect(op.get_bind())

    if name in {uc["name"] for uc in insp.get_unique_constraints(TABLE)}:
        return  # already unique
    index = _find_index(insp, name)
    if index is not None:
        if index["unique"]:
            return  # already unique
        op.drop_index(name, table_name=TABLE)

    op.create_index(name, TABLE, columns, unique=True)


def upgrade():
    for name, columns in INDEXES.items():
        _make_non_unique(name, columns)


def downgrade():
    # Fails if duplicate rows were inserted while the indexes were non-unique.
    for name, columns in INDEXES.items():
        _make_unique(name, columns)
