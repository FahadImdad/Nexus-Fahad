from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        pass
    def footer(self):
        pass

pdf = PDF()
pdf.add_page()
pdf.set_margins(25, 20, 25)
pdf.set_auto_page_break(auto=True, margin=20)

# Sender info
pdf.set_font("Helvetica", "B", 11)
pdf.cell(0, 7, "Muhammad Fahad Imdad", ln=True)
pdf.set_font("Helvetica", "", 9.5)
pdf.cell(0, 6, "fahadimdad966@gmail.com  |  +92 314 7800991", ln=True)
pdf.cell(0, 6, "linkedin.com/in/muhammadfahadimdad  |  fahadimdad.com", ln=True)

pdf.ln(6)

# Recipient
pdf.set_font("Helvetica", "", 10)
pdf.cell(0, 6, "Dr. Aatif Ali Khan", ln=True)
pdf.cell(0, 6, "Department of Civil and Natural Resources Engineering", ln=True)
pdf.cell(0, 6, "University of Canterbury", ln=True)
pdf.cell(0, 6, "Christchurch, New Zealand", ln=True)

pdf.ln(5)

# Subject
pdf.set_font("Helvetica", "B", 10)
pdf.cell(0, 6, "Subject: Application for PhD in Fire Engineering (XR-Based Firefighter Training)", ln=True)

pdf.ln(4)

# Salutation
pdf.set_font("Helvetica", "", 10)
pdf.cell(0, 6, "Dear Dr. Khan,", ln=True)
pdf.ln(2)

def section_heading(pdf, text):
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, text, ln=True)
    pdf.set_font("Helvetica", "", 10)

def para(pdf, text):
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 6, text)
    pdf.ln(2)

para(pdf,
    "I am writing to express my strong interest in the PhD opportunity in Fire Engineering focused on "
    "Extended Reality (XR) as a supplement to firefighter training, as advertised by the University of "
    "Canterbury's Civil Engineering Department. My background in artificial intelligence, computer vision, "
    "and extended reality applications uniquely positions me to contribute meaningfully to this research. "
    "I am eager to apply, and I am also willing to pursue this opportunity as a self-funded PhD candidate "
    "should the funded position be filled or unavailable."
)

section_heading(pdf, "Academic Excellence")
para(pdf,
    "I hold a Bachelor of Science in Computer Science from Salim Habib University, Karachi, Pakistan, "
    "graduating as a Gold Medalist with a CGPA of 3.68/4.0 (83.33%). I received the Dean's Honor Award "
    "for seven consecutive semesters, reflecting consistent academic performance at the highest level. "
    "My foundational training spans machine learning, deep learning, computer vision, natural language "
    "processing, and extended reality systems, a multidisciplinary foundation directly applicable to "
    "XR-based fire training research."
)

section_heading(pdf, "Direct XR & AR Research Experience")
para(pdf,
    "During my research internship at the Smart City Lab, NCAI-NEDUET, one of Pakistan's premier AI "
    "research centers, I developed a fully functional Augmented Reality application for simulating "
    "electronic circuits using Unity and ARCore. This project involved integrating an AI model for "
    "hardware component detection, developing real-time virtual overlays, and building immersive "
    "interactive experiences, precisely the kind of XR development pipeline that underlies immersive "
    "fire scenario construction. This experience gave me hands-on expertise in Unity, ARCore, spatial "
    "computing, and the challenges of translating physical environments into XR experiences."
)

section_heading(pdf, "Fire Safety & Computer Vision")
para(pdf,
    "I have also developed a fire detection system using YOLOv8, trained on video footage for real-time "
    "incident analysis and safety monitoring. While primarily a computer vision application, this project "
    "deepened my understanding of fire behavior, visual detection challenges in dynamic environments, and "
    "the role of AI in safety-critical systems. I see this as a natural bridge to your research, where "
    "analysing real fire scenarios and translating them into authentic XR training environments is central "
    "to the work."
)

section_heading(pdf, "AI & Data Science Expertise")
para(pdf,
    "As an AI Agent Engineer at Beam AI, I design and deploy autonomous AI systems for enterprise clients. "
    "Prior to this, as an AI & Data Science Intern at Systems Limited, I led development of AI systems "
    "including multi-modal pipelines combining Azure OCR, computer vision, and large language models. "
    "These experiences have sharpened my ability to build rigorous, data-driven evaluation frameworks, "
    "a skill directly applicable to analysing training outcomes in your research."
)

section_heading(pdf, "Research Motivation")
para(pdf,
    "The intersection of XR technology and human safety training is an area I find deeply compelling. "
    "Firefighters operate in some of the most extreme and unpredictable environments imaginable, and the "
    "ability to safely simulate those conditions through immersive XR experiences could be genuinely "
    "life-saving. I am particularly excited by the opportunity to work with real firefighters, "
    "understanding their cognitive and physical responses to simulated scenarios, and to produce research "
    "that bridges immersive technology with measurable improvements in training efficacy. I am confident "
    "that my XR development background, fire detection work, and AI expertise make me a strong candidate "
    "to advance this mission under your supervision."
)

section_heading(pdf, "Self-Funding Commitment")
para(pdf,
    "I wish to emphasise that I am fully willing to pursue this PhD as a self-funded candidate if the "
    "funded position is already committed. My priority is the research opportunity itself, and I am "
    "prepared to explore all available funding routes to make that possible."
)

pdf.ln(2)
pdf.set_font("Helvetica", "", 10)
pdf.multi_cell(0, 6,
    "I have enclosed my CV, academic transcript, and English proficiency certificate for your review. "
    "A letter of recommendation from Dr. Samita Bai (Assistant Professor, Department of Computer Science, "
    "Salim Habib University) is available upon request. I would welcome the opportunity to discuss how "
    "my skills and enthusiasm can contribute to your research group."
)
pdf.ln(4)
pdf.cell(0, 6, "Thank you sincerely for your time and consideration.", ln=True)
pdf.ln(6)
pdf.cell(0, 6, "Yours faithfully,", ln=True)
pdf.ln(5)
pdf.set_font("Helvetica", "B", 10)
pdf.cell(0, 6, "Muhammad Fahad Imdad", ln=True)
pdf.set_font("Helvetica", "", 10)
pdf.cell(0, 6, "fahadimdad966@gmail.com  |  +92 314 7800991", ln=True)

output_path = "/Users/fahadimdad/Documents/Nexus-Fahad/02-projects/01-job-applications/04-outputs/Motivation_Letter_UC_PhD_Fahad.pdf"
pdf.output(output_path)
print(f"PDF saved: {output_path}")
