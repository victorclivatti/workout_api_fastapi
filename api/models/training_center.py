from datetime import datetime
from api.contrib.models import BaseModel
from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class TrainingCenterModel(BaseModel):
    __tablename__ = 'training_center'

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    address: Mapped[str] = mapped_column(String(60), nullable=False)
    owner: Mapped[str] = mapped_column(String(30), nullable=False)

    athlete: Mapped['AthleteModel'] = relationship(back_populates='training_center')

    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)