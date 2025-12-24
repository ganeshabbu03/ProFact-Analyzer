from reportlab.pdfgen import canvas

def create_sample_pdf(filename):
    c = canvas.Canvas(filename)
    c.drawString(100, 800, "CONFIDENTIAL CONTRACT AGREEMENT")
    c.drawString(100, 780, "Effective Date: January 15, 2025")
    c.drawString(100, 760, "Between:")
    c.drawString(100, 740, "Party A: Acme Corp (The Buyer)")
    c.drawString(100, 720, "Party B: Beta Ltd (The Provider)")
    
    c.drawString(100, 680, "1. Scope of Work")
    c.drawString(100, 660, "The Provider agrees to deliver 500 units of Widgets.")
    
    c.drawString(100, 620, "2. Payment Terms")
    c.drawString(100, 600, "The total contract value is $50,000 USD, payable within 30 days.")
    
    c.drawString(100, 560, "Signed by:")
    c.drawString(100, 540, "John Doe, CEO of Acme Corp")
    c.drawString(100, 520, "Jane Smith, CTO of Beta Ltd")
    
    c.save()

if __name__ == "__main__":
    create_sample_pdf("sample_contract.pdf")
    print("Created sample_contract.pdf")
