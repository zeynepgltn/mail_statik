import pandas as pd
from datetime import datetime

class MTDisplaysEmailGenerator:
    def __init__(self):
        # MT Displays şirket bilgileri
        self.company_info = {
            'name': 'MT Displays',
            'website': 'www.mtdisplays.com',
            'phone': '+90 262 XXX XX XX',
            'email': 'sales@mtdisplays.com',
            'address': 'Gebze, Kocaeli, Turkey',
            'established': '1993',
            'countries': '84 countries worldwide'
        }
    
    def generate_email_response(self, customer_data, category_result):
        """Kategori ve müşteri bilgisine göre email cevabı üret"""
        
        category = category_result['main']
        sub_category = category_result['sub']
        priority = category_result['priority']
        
        # Email içeriği oluştur
        email_content = {
            'subject': self._generate_subject(customer_data, category, sub_category),
            'body': self._generate_body(customer_data, category, sub_category, priority),
            'priority': priority,
            'follow_up_days': self._get_follow_up_days(category, priority)
        }
        
        return email_content
    
    def _generate_subject(self, customer_data, category, sub_category):
        """Email konu satırı oluştur"""
        company = customer_data.get('company', 'Valued Customer')
        
        subject_templates = {
            'frames_displays': f"MT Displays - Snap Frame Solutions for {company}",
            'display_systems': f"MT Displays - Display System Solutions for {company}",
            'pricing_requests': f"MT Displays - Price Quotation for {company}",
            'business_partnership': f"MT Displays - Partnership Opportunity in {customer_data.get('country', 'Your Region')}",
            'contact_support': f"MT Displays - Response to Your Inquiry",
            'general_inquiry': f"MT Displays - Thank You for Your Interest"
        }
        
        return subject_templates.get(category, f"MT Displays - Response to {company}")
    
    def _generate_body(self, customer_data, category, sub_category, priority):
        """Email içeriği oluştur"""
        
        # Müşteri bilgileri
        name = customer_data.get('name', 'Dear Sir/Madam')
        company = customer_data.get('company', 'your company')
        country = customer_data.get('country', 'your region')
        message = customer_data.get('message', '')
        
        # Temel email yapısı
        email_body = f"""Dear {name},

Thank you for contacting MT Displays regarding {company}'s requirements.

"""
        
        # Kategoriye özel içerik
        if category == 'frames_displays':
            email_body += self._generate_frames_content(company, country, message, sub_category)
        elif category == 'display_systems':
            email_body += self._generate_display_systems_content(company, country, message, sub_category)
        elif category == 'pricing_requests':
            email_body += self._generate_pricing_content(company, country, message, sub_category)
        elif category == 'business_partnership':
            email_body += self._generate_partnership_content(company, country, message, sub_category)
        elif category == 'contact_support':
            email_body += self._generate_contact_content(company, country, message, sub_category)
        else:
            email_body += self._generate_general_content(company, country, message)
        
        # Email sonucu
        email_body += f"""

For immediate assistance, please contact:
Sales Department: {self.company_info['email']}
Phone: {self.company_info['phone']}
Website: {self.company_info['website']}

Best regards,
MT Displays Customer Service Team
{self.company_info['address']}

"Your Reliable Business Partner since {self.company_info['established']}"
Serving customers in {self.company_info['countries']}
"""
        
        return email_body
    
    def _generate_frames_content(self, company, country, message, sub_category):
        """Snap Frame ve çerçeve ürünleri için özel içerik"""
        content = f"""We are pleased to respond to your snap frame and display frame inquiry.

MT Displays specializes in high-quality aluminum snap frames and display solutions:

SNAP FRAME SOLUTIONS:
- Quick-change snap frame systems
- Standard sizes: A4, A3, A2, A1, and custom sizes (including 24" x 36")
- Materials: Anodized aluminum profiles
- Colors: Silver, black, and custom finishes
- Corner options: Mitred and radius corners

TECHNICAL SPECIFICATIONS:
- Profile width: 25mm and 32mm options
- Backing: 1mm aluminum composite or cardboard
- Front protection: 1.5mm clear PETG or acrylic
- Installation: Wall-mounted or free-standing options

CUSTOM SOLUTIONS:
We can manufacture frames to your exact specifications and requirements."""

        if 'extrusion' in message.lower():
            content += f"""

EXTRUSION PROFILES:
Based on your message, we understand you need snap frame extrusions for your own frame assembly:
- Raw aluminum profiles available
- Standard lengths: 3m, 6m
- Custom cutting service available
- Bulk pricing for manufacturers
- Technical support for assembly"""
        
        return content
    
    def _generate_display_systems_content(self, company, country, message, sub_category):
        """Display sistemleri için özel içerik"""
        content = f"""Thank you for your interest in our display system solutions.

MT Displays offers comprehensive display solutions for various applications:

DISPLAY SYSTEMS PORTFOLIO:
- Banner stands (roll-up, pop-up, X-banner)
- Information displays and directory systems
- Menu boards and restaurant displays
- Pavement signs and outdoor displays
- Exhibition and trade show systems

"""
        
        if sub_category == 'menu_systems' or 'menu' in message.lower() or 'restaurant' in message.lower():
            content += """RESTAURANT MENU SOLUTIONS:
- Weather-resistant outdoor menu boards
- LED-illuminated menu displays
- Quick-change menu systems
- A-board style pavement displays
- Digital menu board mounting systems

FEATURES:
- Waterproof construction for outdoor use
- Easy content change mechanism
- Professional appearance
- Various sizes available"""
        
        elif sub_category == 'banner_stands':
            content += """BANNER STAND SOLUTIONS:
- Retractable banner stands (pull-up/roll-up)
- X-banner and L-banner displays
- Fabric and vinyl compatible systems
- Portable and lightweight designs
- Professional carrying cases included"""
        
        return content
    
    def _generate_pricing_content(self, company, country, message, sub_category):
        """Fiyat talepleri için özel içerik"""
        content = f"""We have received your pricing inquiry and our sales team is preparing a detailed quotation.

QUOTATION PROCESS:
- Detailed price analysis based on your specific requirements
- Volume discount calculations
- Shipping cost estimation to {country}
- Payment terms and conditions
- Delivery schedule information

WHAT WE NEED FROM YOU:
- Specific product models and quantities
- Preferred delivery timeline
- Special requirements or customizations

Our sales representative will contact you within 24 hours with:
- Detailed price breakdown
- Product specifications
- Delivery information
- Payment options"""
        
        if 'bulk' in message.lower() or 'wholesale' in message.lower():
            content += """

WHOLESALE PRICING:
- Special rates for bulk orders
- Volume discount tiers
- Long-term partnership benefits
- Dedicated account management"""
        
        return content
    
    def _generate_partnership_content(self, company, country, message, sub_category):
        """İş ortaklığı için özel içerik"""
        content = f"""Thank you for your interest in MT Displays partnership opportunities.

PARTNERSHIP PROGRAM:
We are always looking for reliable partners to expand our presence in {country}.

DISTRIBUTOR BENEFITS:
- Exclusive territorial rights
- Competitive wholesale pricing
- Marketing support materials
- Technical training and support
- Co-marketing opportunities

PARTNERSHIP REQUIREMENTS:
- Established business in display/signage industry
- Local market knowledge and customer base
- Technical and sales support capabilities
- Commitment to MT Displays quality standards

NEXT STEPS:
Our business development team will contact you within 48 hours to discuss:
- Market analysis for {country}
- Partnership terms and conditions
- Training and support programs
- Initial order requirements"""
        
        return content
    
    def _generate_contact_content(self, company, country, message, sub_category):
        """İletişim talepleri için özel içerik"""
        content = f"""We have received your contact request and appreciate your interest in MT Displays.

IMMEDIATE ASSISTANCE:
Our customer service team is ready to help with any questions or requirements you may have.

CONTACT OPTIONS:
- Phone support: {self.company_info['phone']} (Business hours: 09:00-18:00 GMT+3)
- Email support: {self.company_info['email']}
- Technical support: Available for product specifications and installation guidance

Our representative will contact you directly within 24 hours to address your specific needs."""
        
        return content
    
    def _generate_general_content(self, company, country, message):
        """Genel talepler için içerik"""
        content = f"""Thank you for contacting MT Displays. We appreciate your interest in our display solutions.

ABOUT MT DISPLAYS:
Since {self.company_info['established']}, MT Displays has been a leading manufacturer of display systems, serving customers in {self.company_info['countries']}.

OUR PRODUCT RANGE:
- Snap frames and poster displays
- Banner stands and exhibition systems
- Menu boards and information displays
- Retail fixtures and POS displays
- LED and illuminated products
- Custom display solutions

We will review your requirements and provide the most suitable solution for {company}'s needs.

Our sales team will contact you within 48 hours with detailed information and recommendations."""
        
        return content
    
    def _get_follow_up_days(self, category, priority):
        """Takip süresi belirle"""
        if priority == 'HIGH':
            return 1  # 1 gün
        elif priority == 'MEDIUM':
            return 3  # 3 gün
        else:
            return 7  # 1 hafta

def generate_all_emails():
    """Tüm yüksek öncelikli müşteriler için email üret"""
    
    # Veri kategorilendirme sistemi
    from smart_categorizer import MTDisplaysCategorizer
    
    categorizer = MTDisplaysCategorizer()
    email_generator = MTDisplaysEmailGenerator()
    
    # Excel veriyi oku
    df = pd.read_excel('MT veri.xlsx')
    df_clean = df.dropna(subset=['Message Sent by Customer'])
    
    print("MT DISPLAYS - OTOMATIK EMAIL ÜRETICI")
    print("=" * 60)
    
    generated_emails = []
    
    for idx, row in df_clean.iterrows():
        # Müşteri verisi hazırla
        customer_data = {
            'name': row['NAME'],
            'company': row['COMPANY'],
            'country': row['COUNTRY'],
            'email': row['E-MAIL'],
            'message': row['Message Sent by Customer']
        }
        
        # Kategori analizi
        category_result = categorizer.categorize_message(row['Message Sent by Customer'])
        
        # Email üret
        email_content = email_generator.generate_email_response(customer_data, category_result)
        
        # Sadece yüksek öncelikli olanları göster
        if category_result['priority'] == 'HIGH':
            generated_emails.append({
                'customer': customer_data,
                'category': category_result,
                'email': email_content
            })
    
    # Üretilen emailleri göster
    print(f"\nÜRETILEN EMAIL SAYISI: {len(generated_emails)}")
    print(f"YÜKSEK ÖNCELIKLİ MÜŞTERİLER İÇİN OTOMATIK CEVAPLAR:")
    
    for i, email_data in enumerate(generated_emails, 1):
        customer = email_data['customer']
        email = email_data['email']
        category = email_data['category']
        
        print(f"\n" + "="*80)
        print(f"EMAIL #{i}")
        print(f"Müşteri: {customer['company']} ({customer['country']})")
        print(f"Email: {customer['email']}")
        print(f"Kategori: {category['main']} -> {category['sub']}")
        print(f"Öncelik: {category['priority']}")
        print(f"Takip: {email['follow_up_days']} gün içinde")
        print(f"\nKONU: {email['subject']}")
        print(f"\nİÇERİK:")
        print(email['body'])
        print("="*80)
    
    return generated_emails

# Test et
if __name__ == "__main__":
    emails = generate_all_emails()
    print(f"\n{len(emails)} adet yüksek öncelikli email başarıyla üretildi!")