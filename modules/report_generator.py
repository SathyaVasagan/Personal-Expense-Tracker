import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    Table,
    TableStyle
)

from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)

from reportlab.lib.pagesizes import A4

from reportlab.lib import colors

from modules.analyzer import (
    calculate_totals,
    category_breakdown,
    monthly_trend,
    top_expenses
)

from modules.insights import (
    generate_rule_based_insights
)

from modules.ai_insights import (
    generate_ai_insights
)

from ui.charts import (
    get_category_chart,
    get_monthly_trend_chart,
    get_top_expenses_chart
)


# ---------------- PDF REPORT ----------------

def generate_financial_report(df):

    output_path = "financial_report.pdf"

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    # ---------------- CUSTOM STYLES ----------------

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=30,
        textColor=colors.HexColor("#111827"),
        spaceAfter=20
    )

    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=24,
        textColor=colors.HexColor("#1f2937"),
        spaceAfter=12
    )

    body_style = ParagraphStyle(
        "BodyStyle",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=11,
        leading=18,
        textColor=colors.black
    )

    insight_style = ParagraphStyle(
        "InsightStyle",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=11,
        leading=18,
        leftIndent=12,
        bulletIndent=0,
        textColor=colors.black
    )

    elements = []

    # ---------------- TITLE ----------------

    elements.append(
        Paragraph(
            "Financial Analysis Report",
            title_style
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    # ---------------- SUMMARY TABLE ----------------

    totals = calculate_totals(df)

    summary_data = [
        ["Metric", "Amount"],
        ["Total Income", f"Rs. {totals['income']:,.2f}"],
        ["Total Expenses", f"Rs. {totals['expense']:,.2f}"],
        ["Savings", f"Rs. {totals['savings']:,.2f}"]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[220, 220]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 10),

            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),

            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#d1d5db")),

            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),

            ("FONTSIZE", (0, 0), (-1, -1), 11),

            ("BOTTOMPADDING", (0, 1), (-1, -1), 8),

            ("TOPPADDING", (0, 1), (-1, -1), 8)
        ])
    )

    elements.append(
        Paragraph(
            "Executive Summary",
            section_style
        )
    )

    elements.append(summary_table)

    elements.append(
        Spacer(1, 30)
    )

    # ---------------- CATEGORY BREAKDOWN ----------------

    category_data = category_breakdown(df)

    elements.append(
        Paragraph(
            "Category Breakdown",
            section_style
        )
    )

    for category, amount in category_data.items():

        elements.append(
            Paragraph(
                f"• <b>{category}</b>: Rs. {amount:,.2f}",
                body_style
            )
        )

    elements.append(
        Spacer(1, 25)
    )

    # ---------------- RULE INSIGHTS ----------------

    elements.append(
        Paragraph(
            "Smart Insights",
            section_style
        )
    )

    insights = generate_rule_based_insights(df)

    for insight in insights:

        elements.append(
            Paragraph(
                f"• {insight}",
                insight_style
            )
        )

    elements.append(
        Spacer(1, 25)
    )

    # ---------------- AI INSIGHTS ----------------

    elements.append(
        Paragraph(
            "AI Financial Insights",
            section_style
        )
    )

    ai_insights = generate_ai_insights(
        df.to_json()
    )

    ai_lines = ai_insights.split("\n")

    for line in ai_lines:

        line = line.strip()

        if line:

            elements.append(
                Paragraph(
                    f"• {line}",
                    insight_style
                )
            )

    elements.append(
        Spacer(1, 25)
    )

    # ---------------- NEW PAGE ----------------

    elements.append(
        PageBreak()
    )

    # ---------------- CHARTS ----------------

    category_chart = get_category_chart(
        category_data,
        for_pdf=True
    )

    monthly_chart = get_monthly_trend_chart(
        monthly_trend(df),
        for_pdf=True
    )

    top_chart = get_top_expenses_chart(
        top_expenses(df),
        for_pdf=True
    )

    category_path = "category_chart.png"
    monthly_path = "monthly_chart.png"
    top_path = "top_chart.png"

    category_chart.write_image(
        category_path,
        scale=2
    )

    monthly_chart.write_image(
        monthly_path,
        scale=2
    )

    top_chart.write_image(
        top_path,
        scale=2
    )

    chart_sections = [

        (
            "Category Breakdown Chart",
            category_path
        ),

        (
            "Monthly Spending Trend",
            monthly_path
        ),

        (
            "Top Expenses Chart",
            top_path
        )
    ]

    for chart_title, chart_path in chart_sections:

        elements.append(
            Paragraph(
                chart_title,
                section_style
            )
        )

        elements.append(
            Spacer(1, 10)
        )

        elements.append(
            Image(
                chart_path,
                width=500,
                height=300
            )
        )

        elements.append(
            Spacer(1, 30)
        )

    # ---------------- BUILD PDF ----------------

    doc.build(elements)

    # ---------------- CLEANUP ----------------

    for file_path in [
        category_path,
        monthly_path,
        top_path
    ]:

        if os.path.exists(file_path):

            os.remove(file_path)

    return output_path