from pathlib import Path
import cv2


CLASS_NAME_TR = {
    "dent": "Göçük",
    "scratch": "Çizik",
    "crack": "Çatlak",
    "glass shatter": "Cam Kırığı",
    "lamp broken": "Far Kırığı",
    "tire flat": "Patlak Lastik",
}


class DamageDetector:
    def __init__(self, model_path=None, conf=0.25):
        base_dir = Path(__file__).resolve().parent.parent
        self.model_path = Path(model_path) if model_path else base_dir / "models" / "best.pt"
        self.conf = conf
        self.model = None

    def _ensure_model(self):
        if self.model is not None:
            return
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model dosyası bulunamadı: {self.model_path}")
        from ultralytics import YOLO
        self.model = YOLO(str(self.model_path))

    def analyze(self, image_path, output_path):
        self._ensure_model()
        results = self.model.predict(
            source=image_path,
            conf=self.conf,
            save=False,
            verbose=False
        )

        image = cv2.imread(str(image_path))
        if image is None:
            raise FileNotFoundError(f"Görüntü okunamadı: {image_path}")

        detections = []
        names = results[0].names if results else {}

        if results and results[0].boxes is not None:
            for box in results[0].boxes:
                cls_id = int(box.cls[0].item())
                conf = float(box.conf[0].item())
                x1, y1, x2, y2 = [int(v) for v in box.xyxy[0].tolist()]
                class_name = names[cls_id]
                class_name_tr = CLASS_NAME_TR.get(class_name, class_name)

                detections.append({
                    "class_id": cls_id,
                    "class_name": class_name,
                    "class_name_tr": class_name_tr,
                    "confidence": conf,
                    "bbox": [x1, y1, x2, y2]
                })

                label = f"{class_name_tr} {conf:.2f}"
                cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    image, label, (x1, max(25, y1 - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2
                )

        cv2.imwrite(str(output_path), image)

        part_counts = {}
        for d in detections:
            name = d["class_name_tr"]
            part_counts[name] = part_counts.get(name, 0) + 1
        damage_parts = [
            f"{name} ({n})" if n > 1 else name
            for name, n in part_counts.items()
        ]
        avg_conf = sum(d["confidence"] for d in detections) / len(detections) if detections else 0.0

        if not detections:
            damage_status = "Hasar tespit edilmedi"
            damage_level = "Yok"
            estimated_cost = "0 TL"
            note = "Model görüntü üzerinde belirgin bir hasar bulamadı."
        else:
            count = len(detections)
            if count <= 1:
                damage_level = "Düşük"
                estimated_cost = "5.000 - 15.000 TL"
            elif count <= 3:
                damage_level = "Orta"
                estimated_cost = "15.000 - 40.000 TL"
            else:
                damage_level = "Yüksek"
                estimated_cost = "40.000+ TL"

            damage_status = "Hasar tespit edildi"
            note = f"Model {len(detections)} adet hasar bölgesi tespit etti."

        return {
            "damage_status": damage_status,
            "damage_level": damage_level,
            "estimated_cost": estimated_cost,
            "damaged_parts": damage_parts,
            "confidence": avg_conf,
            "note": note,
            "detections": detections,
            "output_image_path": str(output_path),
        }