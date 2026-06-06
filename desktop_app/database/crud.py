"""CRUD helpers for dataset analysis records."""
import json
import logging
from typing import Iterable, Optional, Union

from sqlalchemy.exc import SQLAlchemyError

from .db import Base, SessionLocal, engine
from .models import AnalysisReport, DatasetAnalysis, Message, User

logger = logging.getLogger(__name__)


def init_db():
    """Create all tables if they don't already exist, then run lightweight
    SQLite migrations for any columns added after the DB was first created."""
    Base.metadata.create_all(bind=engine)
    _migrate_sqlite_add_columns()


_USER_MIGRATIONS = [
    ("home_city", "VARCHAR(128)"),
    ("home_district", "VARCHAR(128)"),
    ("home_postal", "VARCHAR(32)"),
    ("home_address", "TEXT"),
    ("home_lat", "FLOAT"),
    ("home_lon", "FLOAT"),
]


def _migrate_sqlite_add_columns():
    """Add missing columns on older SQLite DBs. Safe no-op for fresh DBs."""
    try:
        with engine.connect() as conn:
            existing = {row[1] for row in conn.exec_driver_sql("PRAGMA table_info(users)")}
            for col_name, col_type in _USER_MIGRATIONS:
                if col_name not in existing:
                    conn.exec_driver_sql(f"ALTER TABLE users ADD COLUMN {col_name} {col_type}")
            conn.commit()
    except SQLAlchemyError as exc:
        logger.debug("sqlite column migration skipped: %s", exc)


def _normalize_text_list(value):
    """Accept str, list/tuple or None and return a single string or None."""
    if value is None:
        return None
    if isinstance(value, str):
        return value.strip() or None
    try:
        joined = ", ".join(str(v).strip() for v in value if str(v).strip())
    except TypeError:
        return str(value)
    return joined or None


def save_dataset_analysis(
    dataset_name: str,
    num_classes: Optional[int] = None,
    total_images: Optional[int] = None,
    imbalance_status: Optional[str] = None,
    recommended_augmentations: Optional[Union[str, Iterable[str]]] = None,
    selected_augmentations: Optional[Union[str, Iterable[str]]] = None,
    notes: Optional[str] = None,
) -> Optional[DatasetAnalysis]:
    """Persist a DatasetAnalysis row.

    Returns the created row on success or None on failure. All database errors
    are caught and logged so the caller (UI layer) does not have to worry about
    connection issues taking down the app.
    """
    if not dataset_name or not str(dataset_name).strip():
        logger.warning("save_dataset_analysis called with empty dataset_name")
        return None

    session = SessionLocal()
    try:
        record = DatasetAnalysis(
            dataset_name=str(dataset_name).strip(),
            num_classes=int(num_classes) if num_classes is not None else None,
            total_images=int(total_images) if total_images is not None else None,
            imbalance_status=(imbalance_status or None),
            recommended_augmentations=_normalize_text_list(recommended_augmentations),
            selected_augmentations=_normalize_text_list(selected_augmentations),
            notes=(notes or None),
        )
        session.add(record)
        session.commit()
        session.refresh(record)
        logger.info("DatasetAnalysis saved: id=%s name=%s", record.id, record.dataset_name)
        return record
    except SQLAlchemyError as exc:
        session.rollback()
        logger.exception("Failed to save DatasetAnalysis: %s", exc)
        return None
    except (TypeError, ValueError) as exc:
        session.rollback()
        logger.exception("Invalid DatasetAnalysis payload: %s", exc)
        return None
    finally:
        session.close()


def _brands_to_text(brands):
    if brands is None:
        return None
    if isinstance(brands, str):
        return brands.strip() or None
    try:
        joined = ", ".join(str(b).strip() for b in brands if str(b).strip())
    except TypeError:
        return None
    return joined or None


def list_users():
    """Return all users as plain dicts (same shape used by mock_data)."""
    session = SessionLocal()
    try:
        rows = session.query(User).order_by(User.id.asc()).all()
        return [r.to_dict() for r in rows]
    except SQLAlchemyError as exc:
        logger.exception("list_users failed: %s", exc)
        return []
    finally:
        session.close()


def add_user(payload: dict) -> Optional[dict]:
    """Persist a new user (customer or mechanic). Returns the stored dict or
    None if a user with the same email already exists / DB error occurs."""
    if not payload or not payload.get("email"):
        return None
    email = str(payload["email"]).strip().lower()

    session = SessionLocal()
    try:
        existing = session.query(User).filter(User.email == email).first()
        if existing is not None:
            return None
        row = User(
            first_name=payload.get("first_name", "").strip(),
            last_name=payload.get("last_name", "").strip(),
            phone=str(payload.get("phone", "")).strip(),
            email=email,
            user_type=payload.get("user_type", "customer"),
            mechanic_id=payload.get("mechanic_id") or None,
            company_name=payload.get("company_name") or None,
            company_phone=payload.get("company_phone") or None,
            city=payload.get("city") or None,
            district=payload.get("district") or None,
            postal_code=payload.get("postal_code") or None,
            company_address=payload.get("company_address") or None,
            specialty=payload.get("specialty") or None,
            experience_years=int(payload.get("experience_years") or 0) or None,
            brands=_brands_to_text(payload.get("brands")),
            plate=payload.get("plate") or None,
            car_brand=payload.get("car_brand") or None,
            car_model=payload.get("car_model") or None,
            year=str(payload.get("year") or "") or None,
            photo_path=payload.get("photo_path") or None,
        )
        session.add(row)
        session.commit()
        session.refresh(row)
        return row.to_dict()
    except SQLAlchemyError as exc:
        session.rollback()
        logger.exception("add_user failed: %s", exc)
        return None
    finally:
        session.close()


def update_user_by_email(email: str, fields: dict) -> bool:
    """Update an existing user row identified by email. Returns True if
    a row was updated successfully, False otherwise."""
    if not email or not fields:
        return False
    session = SessionLocal()
    try:
        row = session.query(User).filter(User.email == email.strip().lower()).first()
        if row is None:
            return False
        for key, value in fields.items():
            if key == "brands":
                value = _brands_to_text(value)
            if hasattr(row, key):
                setattr(row, key, value)
        session.commit()
        return True
    except SQLAlchemyError as exc:
        session.rollback()
        logger.exception("update_user_by_email failed: %s", exc)
        return False
    finally:
        session.close()


def save_analysis_report(user_email: str, entry: dict) -> Optional[int]:
    """UI'dan gelen 'entry' sözlüğünü analysis_reports tablosuna yazar ve
    oluşan satırın id'sini döner. Hata durumunda None döner."""
    if not user_email or not entry:
        return None
    analysis = entry.get("analysis") or {}
    vehicle = entry.get("vehicle") or {}
    parts = analysis.get("damaged_parts") or []
    if isinstance(parts, (list, tuple)):
        parts_text = ", ".join(str(p).strip() for p in parts if str(p).strip())
    else:
        parts_text = str(parts)

    session = SessionLocal()
    try:
        row = AnalysisReport(
            user_email=user_email.strip().lower(),
            date=entry.get("date") or "",
            image_path=entry.get("image_path") or None,
            damage_status=analysis.get("damage_status") or None,
            damage_level=analysis.get("damage_level") or None,
            estimated_cost=analysis.get("estimated_cost") or None,
            damaged_parts=parts_text or None,
            confidence=float(analysis.get("confidence")) if analysis.get("confidence") is not None else None,
            note=analysis.get("note") or None,
            vehicle_brand=vehicle.get("brand") or None,
            vehicle_model=vehicle.get("model") or None,
            vehicle_year=str(vehicle.get("year") or "") or None,
            vehicle_plate=vehicle.get("plate") or None,
        )
        session.add(row)
        session.commit()
        session.refresh(row)
        return row.id
    except SQLAlchemyError as exc:
        session.rollback()
        logger.exception("save_analysis_report failed: %s", exc)
        return None
    finally:
        session.close()


def list_analysis_reports(user_email: str):
    """Kullanıcının kayıtlı analizlerini en yeniden en eskiye sıralı,
    UI entry sözlüğü olarak döner."""
    if not user_email:
        return []
    session = SessionLocal()
    try:
        rows = (session.query(AnalysisReport)
                .filter(AnalysisReport.user_email == user_email.strip().lower())
                .order_by(AnalysisReport.id.desc())
                .all())
        return [r.to_entry() for r in rows]
    except SQLAlchemyError as exc:
        logger.exception("list_analysis_reports failed: %s", exc)
        return []
    finally:
        session.close()


def delete_analysis_report(report_id: int) -> bool:
    if not report_id:
        return False
    session = SessionLocal()
    try:
        row = session.query(AnalysisReport).filter(AnalysisReport.id == int(report_id)).first()
        if row is None:
            return False
        session.delete(row)
        session.commit()
        return True
    except (SQLAlchemyError, TypeError, ValueError) as exc:
        session.rollback()
        logger.exception("delete_analysis_report failed: %s", exc)
        return False
    finally:
        session.close()


def save_message(mechanic_id, sender, text=None, attachment=None, time_label=None):
    """Bir sohbet mesajını kalıcı olarak kaydeder. Başarılıysa dict, hata
    durumunda None döner — UI bu durumda yine de bellekte çalışmaya devam eder."""
    if not mechanic_id or not sender:
        return None
    attachment = attachment or {}
    entry = attachment.get("entry")
    session = SessionLocal()
    try:
        row = Message(
            mechanic_id=str(mechanic_id),
            sender=str(sender),
            text=(text or None),
            attachment_title=attachment.get("title") or None,
            attachment_summary=attachment.get("summary") or None,
            attachment_entry=json.dumps(entry, ensure_ascii=False) if entry is not None else None,
            time_label=time_label or None,
        )
        session.add(row)
        session.commit()
        session.refresh(row)
        return row.to_dict()
    except SQLAlchemyError as exc:
        session.rollback()
        logger.exception("save_message failed: %s", exc)
        return None
    finally:
        session.close()


def list_messages(mechanic_id):
    """Belirli bir tamirciyle olan sohbetin tüm mesajlarını zaman sırasıyla döner."""
    if not mechanic_id:
        return []
    session = SessionLocal()
    try:
        rows = (session.query(Message)
                .filter(Message.mechanic_id == str(mechanic_id))
                .order_by(Message.id.asc())
                .all())
        return [r.to_dict() for r in rows]
    except SQLAlchemyError as exc:
        logger.exception("list_messages failed: %s", exc)
        return []
    finally:
        session.close()


def list_all_messages():
    """Tüm sohbet mesajlarını tamirci kimliğine göre gruplandırılmış olarak
    döner — uygulama açılışında hafızadaki sohbetleri yeniden kurmak için kullanılır."""
    session = SessionLocal()
    try:
        rows = session.query(Message).order_by(Message.id.asc()).all()
        grouped = {}
        for r in rows:
            grouped.setdefault(r.mechanic_id, []).append(r.to_dict())
        return grouped
    except SQLAlchemyError as exc:
        logger.exception("list_all_messages failed: %s", exc)
        return {}
    finally:
        session.close()


# ---------------------------------------------------------------------------
# Example usage (run this module directly to test the connection):
#
#   python -m desktop_app.database.crud
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    init_db()
    row = save_dataset_analysis(
        dataset_name="car_damage_v1",
        num_classes=4,
        total_images=1250,
        imbalance_status="imbalanced",
        recommended_augmentations=["horizontal_flip", "random_brightness", "cutout"],
        selected_augmentations=["horizontal_flip", "random_brightness"],
        notes="İlk deneme kaydı.",
    )
    print("Saved:", row)
