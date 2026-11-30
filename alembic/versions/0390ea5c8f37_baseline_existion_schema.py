"""baseline existing schema"""

from typing import Sequence, Union

revision: str = "0390ea5c8f37"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """기존 데이터베이스를 기준점으로 등록한다."""
    pass


def downgrade() -> None:
    """기존 데이터베이스 스키마를 유지한다."""
    pass
