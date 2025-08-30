from docx import Document
from docx.shared import Inches
import pandas as pd
import os

# Paths
train_path = "./runs/detect/train"
val_path = "./runs/detect/val2"
predict_path = "./runs/detect/predict"
output_doc = "./oralvis_report.docx"

# Create doc
doc = Document()
doc.add_heading("OralVis AI Tooth Detection - Training Report", 0)

# Section 1: Approach
doc.add_heading("1. Approach", level=1)
doc.add_paragraph(
    "We trained a YOLOv8 (nano variant) model on dental panoramic images with FDI tooth numbering. "
    "The dataset was split into 80% training, 10% validation, and 10% test. "
    "Pretrained weights (yolov8n.pt) were used with transfer learning. "
    "Training was performed on CPU due to limited compute resources."
)

# Section 2: Metrics from val2
doc.add_heading("2. Model Evaluation Metrics", level=1)
results_csv = os.path.join(val_path, "results.csv")
if os.path.exists(results_csv):
    df = pd.read_csv(results_csv)
    # Take last row as final
    last = df.iloc[-1]
    doc.add_paragraph(f"Precision: {last['metrics/precision(B)']:.3f}")
    doc.add_paragraph(f"Recall: {last['metrics/recall(B)']:.3f}")
    doc.add_paragraph(f"mAP@50: {last['metrics/mAP50(B)']:.3f}")
    doc.add_paragraph(f"mAP@50-95: {last['metrics/mAP50-95(B)']:.3f}")
else:
    doc.add_paragraph("Metrics file not found.")

# Section 3: Confusion Matrix
doc.add_heading("3. Confusion Matrix", level=1)
cm_path = os.path.join(val_path, "confusion_matrix.png")
if os.path.exists(cm_path):
    doc.add_picture(cm_path, width=Inches(5))

# Section 4: Training Curves
doc.add_heading("4. Training Curves", level=1)
res_path = os.path.join(train_path, "results.png")
if os.path.exists(res_path):
    doc.add_picture(res_path, width=Inches(5))

# Section 5: Sample Predictions
doc.add_heading("5. Sample Predictions", level=1)
if os.path.exists(predict_path):
    pred_imgs = [f for f in os.listdir(predict_path) if f.endswith((".jpg",".png"))]
    for i, img in enumerate(pred_imgs[:3]):  # add up to 3 samples
        doc.add_picture(os.path.join(predict_path, img), width=Inches(4))

# Section 6: GitHub repo
doc.add_heading("6. GitHub Repository", level=1)
doc.add_paragraph("Repository Link: [Add your GitHub link here]")

# Save doc
doc.save(output_doc)
print("Report saved to", output_doc)
