from sqlalchemy import Column, DateTime, Float, Integer, String

from config.database import Base


class EtlExecutionSummary(Base):

    __tablename__ = "etl_execution_summary"

    batch_id = Column(
        String(32),
        primary_key=True
    )

    started_at = Column(DateTime, nullable=False)
    completed_at = Column(DateTime, nullable=False)
    total_extracted_records = Column(Integer, nullable=False)
    total_valid_records = Column(Integer, nullable=False)
    total_rejected_records = Column(Integer, nullable=False)
    consolidated_sales_records = Column(Integer, nullable=False)
    consolidated_inventory_records = Column(Integer, nullable=False)
    execution_time_seconds = Column(Float, nullable=False)
