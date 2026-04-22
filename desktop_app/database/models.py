"""ORM models for the autodamage database."""
from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String, Text

from .db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(128), nullable=False)
    last_name = Column(String(128), nullable=False)
    phone = Column(String(64), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    user_type = Column(String(32), nullable=False, default="customer")

    mechanic_id = Column(String(64), nullable=True, index=True)
    company_name = Column(String(255), nullable=True)
    company_phone = Column(String(64), nullable=True)
    city = Column(String(128), nullable=True)
    district = Column(String(128), nullable=True)
    postal_code = Column(String(32), nullable=True)
    company_address = Column(Text, nullable=True)
    specialty = Column(String(255), nullable=True)
    experience_years = Column(Integer, nullable=True)
    brands = Column(Text, nullable=True)

    plate = Column(String(64), nullable=True)
    car_brand = Column(String(128), nullable=True)
    car_model = Column(String(128), nullable=True)
    year = Column(String(16), nullable=True)
    photo_path = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self):
        brands_list = []
        if self.brands:
            brands_list = [b.strip() for b in self.brands.split(",") if b.strip()]
        return {
            "first_name": self.first_name or "",
            "last_name": self.last_name or "",
            "phone": self.phone or "",
            "email": self.email or "",
            "user_type": self.user_type or "customer",
            "mechanic_id": self.mechanic_id or "",
            "company_name": self.company_name or "",
            "company_phone": self.company_phone or "",
            "city": self.city or "",
            "district": self.district or "",
            "postal_code": self.postal_code or "",
            "company_address": self.company_address or "",
            "specialty": self.specialty or "",
            "experience_years": self.experience_years or 0,
            "brands": brands_list,
            "plate": self.plate or "",
            "car_brand": self.car_brand or "",
            "car_model": self.car_model or "",
            "year": self.year or "",
            "photo_path": self.photo_path or "",
        }


class AnalysisReport(Base):
    """Kullanıcıya özel kaydedilmiş hasar analizleri. UI'daki 'Kayıtlı Analizler'
    sayfasını besler; kullanıcı çıkış yapıp tekrar giriş yaptığında buradan yüklenir."""

    __tablename__ = "analysis_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_email = Column(String(255), nullable=False, index=True)
    date = Column(String(32), nullable=False)
    image_path = Column(Text, nullable=True)

    damage_status = Column(String(64), nullable=True)
    damage_level = Column(String(64), nullable=True)
    estimated_cost = Column(String(64), nullable=True)
    damaged_parts = Column(Text, nullable=True)
    confidence = Column(Float, nullable=True)
    note = Column(Text, nullable=True)

    vehicle_brand = Column(String(128), nullable=True)
    vehicle_model = Column(String(128), nullable=True)
    vehicle_year = Column(String(16), nullable=True)
    vehicle_plate = Column(String(64), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def to_entry(self):
        parts_list = []
        if self.damaged_parts:
            parts_list = [p.strip() for p in self.damaged_parts.split(",") if p.strip()]
        return {
            "db_id": self.id,
            "date": self.date or "",
            "image_path": self.image_path or "",
            "analysis": {
                "damage_status": self.damage_status or "",
                "damage_level": self.damage_level or "",
                "estimated_cost": self.estimated_cost or "",
                "damaged_parts": parts_list,
                "confidence": float(self.confidence) if self.confidence is not None else 0.0,
                "note": self.note or "",
            },
            "vehicle": {
                "brand": self.vehicle_brand or "",
                "model": self.vehicle_model or "",
                "year": self.vehicle_year or "",
                "plate": self.vehicle_plate or "",
            },
        }


class DatasetAnalysis(Base):
    __tablename__ = "dataset_analyses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    dataset_name = Column(String(255), nullable=False, index=True)
    num_classes = Column(Integer, nullable=True)
    total_images = Column(Integer, nullable=True)
    imbalance_status = Column(String(64), nullable=True)
    recommended_augmentations = Column(Text, nullable=True)
    selected_augmentations = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return (
            f"<DatasetAnalysis(id={self.id}, "
            f"dataset_name={self.dataset_name!r}, "
            f"created_at={self.created_at})>"
        )
