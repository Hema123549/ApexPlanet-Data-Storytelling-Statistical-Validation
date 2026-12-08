from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
import os

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Theme colors
BG = RGBColor(18, 24, 38)
ACCENT = RGBColor(0, 190, 180)
WHITE = RGBColor(245, 247, 250)
GRAY = RGBColor(180, 190, 205)

def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BG
    shape.line.fill.background()

def add_text(slide, text, x, y, w, h,
             size=20, color=WHITE, bold=False):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )

    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)

    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color

    return box

def add_title(slide, title, subtitle=None):
    add_text(slide, title, 0.7, 0.35, 12, 0.65,
             30, ACCENT, True)

    if subtitle:
        add_text(slide, subtitle, 0.75, 1.05, 11.8, 0.45,
                 14, GRAY)

def add_bullet_list(slide, items, x=1, y=1.8,
                    width=11.2, font_size=21):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(width), Inches(5)
    )

    tf = box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(font_size)
        p.font.color.rgb = WHITE
        p.space_after = Pt(18)

def add_slide(title, subtitle=None, bullets=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title, subtitle)

    if bullets:
        add_bullet_list(slide, bullets)

    return slide

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

add_text(
    slide,
    "CUSTOMER REVENUE\nINTELLIGENCE",
    0.9, 1.5, 11.5, 1.8,
    38, ACCENT, True
)

add_text(
    slide,
    "Data Storytelling & Statistical Validation",
    1.0, 3.55, 10.5, 0.6,
    23, WHITE
)

add_text(
    slide,
    "ApexPlanet Data Analytics Internship | Task 4",
    1.0, 4.35, 10.5, 0.5,
    17, GRAY
)

# Slide 2: Business Objective
add_slide(
    "01 | BUSINESS OBJECTIVE",
    "Understanding customer behaviour and revenue performance",
    [
        "Analyze customer purchasing behaviour.",
        "Identify valuable customer segments.",
        "Evaluate revenue contribution and performance.",
        "Validate business assumptions through statistical testing.",
        "Recommend data-driven strategies for business growth."
    ]
)

# Slide 3: Dataset Overview
add_slide(
    "02 | DATASET OVERVIEW",
    "A snapshot of the business dataset",
    [
        "Total transactions: 1,000",
        "Unique customers: 947",
        "Analysis period: January 2025 – January 2026",
        "Total revenue: ₹139.40 Million",
        "Average customer value: ₹147,201.10",
        "Data dimensions: 12 original columns"
    ]
)

# Slide 4: Data Quality
add_slide(
    "03 | DATA QUALITY & PREPARATION",
    "Building a reliable foundation for analysis",
    [
        "20 missing Age values identified and handled.",
        "13 missing City values identified and handled.",
        "52 Customer ID–Customer Name inconsistencies detected.",
        "No exact duplicate rows found.",
        "Validated the cleaned dataset before analysis.",
        "Created additional time and age-group features."
    ]
)

# Slide 5: Revenue Analysis
add_slide(
    "04 | REVENUE ANALYSIS",
    "Understanding revenue performance",
    [
        "Total revenue: ₹139.40 Million.",
        "Electronics was the highest-revenue category in the analysis.",
        "Revenue performance was evaluated across products and categories.",
        "Customer purchasing patterns revealed opportunities to improve retention.",
        "Revenue analysis supports better product and marketing decisions."
    ]
)

# Slide 6: Customer Segmentation
slide = add_slide(
    "05 | CUSTOMER SEGMENTATION",
    "Four customer groups identified using RFM analysis and K-Means",
    [
        "Dormant Low-Value: 360 customers | ₹33.22M revenue",
        "Recent Low-Value: 356 customers | ₹32.96M revenue",
        "High-Value Occasional: 179 customers | ₹57.05M revenue",
        "Loyal High-Value: 52 customers | ₹16.17M revenue",
        "High-value segments contributed 52.53% of total revenue."
    ]
)

# Slide 7: Statistical Method
add_slide(
    "06 | HYPOTHESIS TESTING",
    "Comparing total customer spending by gender",
    [
        "Method: Independent Samples Welch's T-Test.",
        "Null hypothesis: No significant difference in average spending.",
        "Alternative hypothesis: A significant difference exists.",
        "Male customers analyzed: 468.",
        "Female customers analyzed: 445.",
        "Significance level: 0.05 | Confidence level: 95%."
    ]
)

# Slide 8: Statistical Results
add_slide(
    "07 | STATISTICAL RESULTS",
    "The observed difference was not statistically significant",
    [
        "Male average spending: ₹143,641.79.",
        "Female average spending: ₹138,779.51.",
        "Mean difference: ₹4,862.28.",
        "T-statistic: 0.6209.",
        "P-value: 0.534797.",
        "95% confidence interval: -₹10,505.79 to ₹20,230.35.",
        "Decision: Fail to reject the null hypothesis."
    ]
)

# Slide 9: Statistical Visualizations
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "08 | STATISTICAL VISUALIZATIONS",
    "Customer-level spending comparison"
)

chart_path = "outputs/charts/average_sales_by_gender.png"

if os.path.exists(chart_path):
    slide.shapes.add_picture(
    chart_path,
    Inches(3.15), Inches(1.7),
    width=Inches(7.0)
)
else:
    add_text(slide, "Average sales chart not found.",
             2, 3, 9, 1, 20, WHITE)

# Slide 10: Business Recommendations
add_slide(
    "09 | BUSINESS RECOMMENDATIONS",
    "Turning analytical findings into business actions",
    [
        "Develop retention campaigns for high-value customers.",
        "Re-engage dormant customers with personalized offers.",
        "Encourage repeat purchases through loyalty strategies.",
        "Analyze product preferences for cross-selling opportunities.",
        "Prioritize purchasing behaviour over gender-based targeting."
    ]
)

# Slide 11: Conclusion
add_slide(
    "10 | FINAL CONCLUSION",
    "Data-driven insights for sustainable business growth",
    [
        "Customer segmentation revealed distinct purchasing patterns.",
        "High-value customers generated a major share of revenue.",
        "The statistical test found no significant gender-based spending difference.",
        "Customer retention and personalized marketing offer opportunities.",
        "Data-driven decision-making can support stronger business performance."
    ]
)

# Slide 12: Thank You
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

add_text(
    slide,
    "THANK YOU!",
    2.0, 2.3, 9.5, 1.0,
    42, ACCENT, True
)

add_text(
    slide,
    "Questions & Discussion",
    2.0, 3.55, 9.5, 0.6,
    23, WHITE
)

add_text(
    slide,
    "ApexPlanet Data Analytics Internship | Task 4",
    2.0, 4.4, 9.5, 0.5,
    16, GRAY
)

# Save presentation
os.makedirs("presentation", exist_ok=True)

output_path = "presentation/Customer_Revenue_Intelligence_Presentation_Updated.pptx"

prs.save(output_path)

print("PowerPoint presentation generated successfully!")
print("Total slides:", len(prs.slides))
print("Saved at:", output_path)