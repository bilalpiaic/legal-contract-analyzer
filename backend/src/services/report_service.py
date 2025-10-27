from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from io import BytesIO
from datetime import datetime

class ReportService:
    def generate_report(self, analysis: dict) -> bytes:
        """Generate a professional PDF report from contract analysis"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        
        # Container for PDF elements
        elements = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
        )
        
        # Title
        elements.append(Paragraph("Contract Analysis Report", title_style))
        elements.append(Spacer(1, 0.2 * inch))
        
        # Contract Information
        elements.append(Paragraph("Contract Information", heading_style))
        
        info_data = [
            ['Contract ID:', analysis.get('id', 'N/A')],
            ['File Name:', analysis.get('file_name', 'N/A')],
            ['Format:', analysis.get('format', 'N/A').upper()],
            ['Status:', analysis.get('status', 'N/A').capitalize()],
            ['Created:', analysis.get('created_at', 'N/A')],
            ['Updated:', analysis.get('updated_at', 'N/A')],
        ]
        
        info_table = Table(info_data, colWidths=[2*inch, 4*inch])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#ecf0f1')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elements.append(info_table)
        elements.append(Spacer(1, 0.3 * inch))
        
        # Key Terms Section
        key_terms = analysis.get('key_terms', [])
        elements.append(Paragraph(f"Key Terms Extracted ({len(key_terms)})", heading_style))
        
        if key_terms:
            # Group by term type
            terms_by_type = {}
            for term in key_terms:
                term_type = term.get('term_type', 'UNKNOWN')
                if term_type not in terms_by_type:
                    terms_by_type[term_type] = []
                terms_by_type[term_type].append(term.get('value', ''))
            
            # Create table data
            terms_data = [['Type', 'Values']]
            for term_type, values in sorted(terms_by_type.items()):
                terms_data.append([
                    term_type,
                    ', '.join(values[:5]) + ('...' if len(values) > 5 else '')
                ])
            
            terms_table = Table(terms_data, colWidths=[1.5*inch, 4.5*inch])
            terms_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ]))
            elements.append(terms_table)
        else:
            elements.append(Paragraph("<i>No key terms extracted</i>", styles['Normal']))
        
        elements.append(Spacer(1, 0.3 * inch))
        
        # Unusual Clauses Section
        unusual_clauses = analysis.get('unusual_clauses', [])
        elements.append(Paragraph(f"Unusual Clauses ({len(unusual_clauses)})", heading_style))
        
        if unusual_clauses:
            for i, clause in enumerate(unusual_clauses, 1):
                clause_text = f"<b>{i}. Score: {clause.get('deviation_score', 0):.2f}</b><br/>"
                clause_text += f"{clause.get('clause_text', 'N/A')[:200]}...<br/>"
                clause_text += f"<i>{clause.get('explanation', 'No explanation')}</i>"
                elements.append(Paragraph(clause_text, styles['Normal']))
                elements.append(Spacer(1, 0.15 * inch))
        else:
            elements.append(Paragraph("<i>No unusual clauses detected</i>", styles['Normal']))
        
        elements.append(Spacer(1, 0.3 * inch))
        
        # Potential Issues Section
        potential_issues = analysis.get('potential_issues', [])
        elements.append(Paragraph(f"Potential Issues ({len(potential_issues)})", heading_style))
        
        if potential_issues:
            issues_data = [['Severity', 'Type', 'Description']]
            for issue in potential_issues:
                issues_data.append([
                    issue.get('severity_level', 'N/A'),
                    issue.get('issue_type', 'N/A'),
                    issue.get('description', 'N/A')[:100]
                ])
            
            issues_table = Table(issues_data, colWidths=[1*inch, 1.5*inch, 3.5*inch])
            issues_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ]))
            elements.append(issues_table)
        else:
            elements.append(Paragraph("<i>No potential issues identified</i>", styles['Normal']))
        
        # Footer
        elements.append(Spacer(1, 0.5 * inch))
        footer_text = f"<i>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</i>"
        elements.append(Paragraph(footer_text, styles['Normal']))
        
        # Build PDF
        doc.build(elements)
        
        buffer.seek(0)
        return buffer.getvalue()
