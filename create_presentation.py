#!/usr/bin/env python3
"""
Generate a professional PowerPoint presentation for the Milk Adulteration Detection project.
Requires: python-pptx (pip install python-pptx)
Usage: python create_presentation.py
Output: Milk_Adulteration_Detection_Presentation.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Color scheme (blue-green lab aesthetic)
COLOR_ACCENT = RGBColor(13, 148, 136)  # #0d9488 teal
COLOR_ACCENT2 = RGBColor(29, 78, 216)  # #1d4ed8 blue
COLOR_BG = RGBColor(231, 246, 245)  # #e7f6f5 light
COLOR_TEXT = RGBColor(15, 23, 42)  # #0f172a dark
COLOR_WHITE = RGBColor(255, 255, 255)

def add_title_slide(prs, title, subtitle):
    """Add a title slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = COLOR_ACCENT
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_frame.paragraphs[0].font.size = Pt(54)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = COLOR_WHITE
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(2))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    subtitle_frame.text = subtitle
    subtitle_frame.paragraphs[0].font.size = Pt(24)
    subtitle_frame.paragraphs[0].font.color.rgb = COLOR_WHITE

def add_content_slide(prs, title, content_list, presenter=None):
    """Add a content slide with bullet points."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = COLOR_WHITE
    
    # Header bar
    header_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    header_shape.fill.solid()
    header_shape.fill.fore_color.rgb = COLOR_ACCENT
    header_shape.line.color.rgb = COLOR_ACCENT
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(8), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_frame.paragraphs[0].font.size = Pt(36)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = COLOR_WHITE
    
    # Presenter label
    if presenter:
        presenter_box = slide.shapes.add_textbox(Inches(7.5), Inches(0.15), Inches(2), Inches(0.6))
        presenter_frame = presenter_box.text_frame
        presenter_frame.text = f"Presenter: {presenter}"
        presenter_frame.paragraphs[0].font.size = Pt(12)
        presenter_frame.paragraphs[0].font.italic = True
        presenter_frame.paragraphs[0].font.color.rgb = COLOR_WHITE
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(0.75), Inches(1.2), Inches(8.5), Inches(5.5))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(content_list):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = COLOR_TEXT
        p.space_before = Pt(6)
        p.space_after = Pt(6)
        p.level = 0

def add_two_column_slide(prs, title, left_title, left_content, right_title, right_content, presenter=None):
    """Add a two-column slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = COLOR_WHITE
    
    # Header bar
    header_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    header_shape.fill.solid()
    header_shape.fill.fore_color.rgb = COLOR_ACCENT
    header_shape.line.color.rgb = COLOR_ACCENT
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(8), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_frame.paragraphs[0].font.size = Pt(36)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = COLOR_WHITE
    
    # Left column
    left_header = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(4), Inches(0.4))
    left_header_frame = left_header.text_frame
    left_header_frame.text = left_title
    left_header_frame.paragraphs[0].font.size = Pt(20)
    left_header_frame.paragraphs[0].font.bold = True
    left_header_frame.paragraphs[0].font.color.rgb = COLOR_ACCENT
    
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.7), Inches(4.2), Inches(5))
    left_frame = left_box.text_frame
    left_frame.word_wrap = True
    for i, item in enumerate(left_content):
        if i == 0:
            p = left_frame.paragraphs[0]
        else:
            p = left_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT
        p.space_before = Pt(4)
        p.space_after = Pt(4)
    
    # Right column
    right_header = slide.shapes.add_textbox(Inches(5.2), Inches(1.2), Inches(4), Inches(0.4))
    right_header_frame = right_header.text_frame
    right_header_frame.text = right_title
    right_header_frame.paragraphs[0].font.size = Pt(20)
    right_header_frame.paragraphs[0].font.bold = True
    right_header_frame.paragraphs[0].font.color.rgb = COLOR_ACCENT2
    
    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.7), Inches(4.2), Inches(5))
    right_frame = right_box.text_frame
    right_frame.word_wrap = True
    for i, item in enumerate(right_content):
        if i == 0:
            p = right_frame.paragraphs[0]
        else:
            p = right_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT
        p.space_before = Pt(4)
        p.space_after = Pt(4)

def create_presentation():
    """Create the full presentation."""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    add_title_slide(prs, 
        "Milk Adulteration Detection",
        "An IoT and Machine Learning Solution for Food Safety\n7-Slide Detailed Project Deck")

    # Slide 2: Problem + Objectives (Presenter 1)
    add_content_slide(prs, "Problem Statement and Objectives", [
        "Milk adulteration impacts food safety, farmer income, and consumer trust at scale.",
        "Current lab-first workflows are accurate but slow, costly, and inaccessible in field settings.",
        "Project objective: design a rapid, portable, and interpretable detection prototype for common adulterants.",
        "Target adulterants: water, detergent, starch, urea, and mixed contamination, plus pure milk baseline.",
        "Design goals: fast inference, transparent confidence, blind demonstration workflow, and IoT-ready integration."
    ], "Presenter 1")

    # Slide 3: System Architecture + Workflow (Presenter 2)
    add_content_slide(prs, "End-to-End System Architecture", [
        "Input channels: manual form entry, blind demo samples, preset category samples, and ESP32 auto-record path.",
        "Feature vector: pH, conductivity, density, turbidity, temperature, iodine reaction, and milk type.",
        "Processing pipeline: feature normalization -> detection engine -> confidence calibration -> visual explanation.",
        "Detection engine combines rules-based screening and Random Forest classification for robust decisions.",
        "Frontend supports progress-stage animation and auto-scroll to prediction output for demo clarity."
    ], "Presenter 2")

    # Slide 4: Data Generation + Training Strategy (Presenter 4)
    add_two_column_slide(prs, "Data Engineering and Model Training",
        "Dataset Design",
        [
            "Realistic synthetic generation with milk-type baselines (cow, buffalo, toned).",
            "Temperature-aware conductivity and density behavior modeled at runtime.",
            "Adulterant effect functions for water, detergent, starch, urea, and mixed.",
            "Demo-boost prototypes added for clean classroom showcase patterns.",
            "Final training corpus: 10,200 labeled samples across 6 classes."
        ],
        "Training Pipeline",
        [
            "Random Forest with preprocessing via ColumnTransformer.",
            "OneHotEncoder for milk type + StandardScaler for numeric features.",
            "80/20 split with held-out evaluation for realistic validation.",
            "Probability calibration: temperature scaling 1.5 + smoothing 0.06.",
            "Model artifact exported for Flask web inference and CLI detection."
        ],
        "Presenter 4")

    # Slide 5: Results + Demo Cases (Presenter 3)
    add_content_slide(prs, "Validation Results and Live Demo Evidence", [
        "Performance summary: Macro F1 = 0.772 with balanced multiclass behavior on test data.",
        "Demo case A1 (water): predicted water at 95% confidence, ground truth matched.",
        "Demo case A2 (detergent): predicted detergent at 85.3% confidence, ground truth matched.",
        "Demo case B2 (pure): predicted pure milk at 93% confidence, ground truth matched.",
        "Interpretability delivered via class probability bars and human-readable adulteration flags."
    ], "Presenter 3")

    # Slide 6: Innovation + Team Execution (All Presenters)
    add_two_column_slide(prs, "Project Strengths and 4-Person Delivery Plan",
        "Key Innovations",
        [
            "Blind demo mode to reduce presentation bias and label leakage.",
            "Physics-informed data synthesis instead of naive random generation.",
            "Hybrid rules + ML strategy for better reliability under noisy inputs.",
            "UX enhancements: staged progress verbs, technical panel, auto-scroll results.",
            "Modular architecture prepared for future hardware ingestion."
        ],
        "Presenter Responsibilities",
        [
            "Presenter 1: Problem framing, motivation, and project value.",
            "Presenter 2: Architecture, features, and inference pipeline walkthrough.",
            "Presenter 3: Live blind demo with interpretation of prediction outputs.",
            "Presenter 4: Data science rationale, training strategy, and metrics.",
            "Presenter 1 closing: roadmap, impact, and Q&A moderation."
        ],
        "All")

    # Slide 7: Roadmap + Closing
    add_content_slide(prs, "Roadmap, Deployment Plan, and Closing", [
        "Immediate next step: replace simulated ESP32 stream with real serial ingestion and device calibration routines.",
        "Short-term expansion: support additional contaminants and larger real-world validation datasets.",
        "Productization path: mobile app, cloud sync, traceability records, and role-based dashboard access.",
        "Compliance path: field pilots, benchmark studies, and regulatory-aligned reporting.",
        "Closing message: this prototype demonstrates fast, explainable, and scalable milk quality screening."
    ], "Presenter 1")
    
    # Save
    output_file = "Milk_Adulteration_Detection_Presentation.pptx"
    prs.save(output_file)
    print(f"✅ Presentation created: {output_file}")
    print(f"📊 Total slides: {len(prs.slides)}")

if __name__ == "__main__":
    try:
        create_presentation()
    except ImportError:
        print("❌ Error: python-pptx not installed")
        print("Install with: pip install python-pptx")
        exit(1)
    except Exception as e:
        print(f"❌ Error creating presentation: {e}")
        exit(1)
