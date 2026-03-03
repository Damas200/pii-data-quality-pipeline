import pandera.pandas as pa
from pandera import Check
import pandas as pd


CustomerSchema = pa.DataFrameSchema(
    {
        "customer_id": pa.Column(
            int,
            checks=[Check.gt(0)],
            unique=True,
            nullable=False,
        ),

        "first_name": pa.Column(
            str,
            checks=[
                Check.str_length(2, 50),
                Check(lambda s: s.str.match(r"^[A-Za-z]+$", na=False)),
            ],
            nullable=False,
        ),

        "last_name": pa.Column(
            str,
            checks=[
                Check.str_length(2, 50),
                Check(lambda s: s.str.match(r"^[A-Za-z]+$", na=False)),
            ],
            nullable=False,
        ),

        "email": pa.Column(
            str,
            checks=[
                Check(lambda s: s.str.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", na=False))
            ],
            nullable=False,
        ),

        "phone": pa.Column(
            str,
            checks=[
                Check(lambda s: s.str.match(r"^\d{3}-\d{3}-\d{4}$", na=False))
            ],
            nullable=False,
        ),

        "date_of_birth": pa.Column(
            pa.DateTime,
            nullable=False,
        ),

        "address": pa.Column(
            str,
            checks=[Check.str_length(10, 200)],
            nullable=False,
        ),

        "income": pa.Column(
            float,
            checks=[Check.ge(0), Check.le(10_000_000)],
            nullable=False,
        ),

        "account_status": pa.Column(
            str,
            checks=[Check.isin(["active", "inactive", "suspended"])],
            nullable=False,
        ),

        "created_date": pa.Column(
            pa.DateTime,
            nullable=False,
        ),
    },
    coerce=True,
)


def validate_dataframe(df: pd.DataFrame):
    """
    Validate DataFrame against defined schema.
    Raises SchemaErrors if violations exist.
    """
    CustomerSchema.validate(df, lazy=True)