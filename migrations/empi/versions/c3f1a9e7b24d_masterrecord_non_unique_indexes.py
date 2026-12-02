"""masterrecord non-unique indexes

Revision ID: c3f1a9e7b24d
Revises: 671a25b470d9
Create Date: 2026-12-02 12:25:00.000000

"""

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


def upgrade():
    for name, columns in INDEXES.items():
        # The uniqueness may be a UNIQUE constraint ("<table>_<col>_key" is Postgres's
        # name for one) or a unique index, so drop whichever exists. IF EXISTS keeps this
        # working offline (--sql), where the database can't be inspected.
        op.drop_constraint(name, TABLE, type_="unique", if_exists=True)
        op.drop_index(name, table_name=TABLE, if_exists=True)
        op.create_index(name, TABLE, columns, unique=False)


def downgrade():
    # Fails if duplicate rows were inserted while the indexes were non-unique.
    for name, columns in INDEXES.items():
        op.drop_index(name, table_name=TABLE, if_exists=True)
        op.create_index(name, TABLE, columns, unique=True)
