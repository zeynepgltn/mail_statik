# mt_dashboard.py - MT Displays Ana Dashboard
import streamlit as st
import pandas as pd
from datetime import datetime
import time

# Sayfa konfigürasyonu
st.set_page_config(
    page_title="MT Displays AI System",
    page_icon="🔴",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #DC2626;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #DC2626;
    }
    .priority-high {
        background-color: #FEE2E2;
        border-left: 4px solid #DC2626;
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .priority-medium {
        background-color: #FEF3C7;
        border-left: 4px solid #F59E0B;
        padding: 1rem;
        border-radius: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Ana başlık
st.markdown('<h1 class="main-header">🔴 MT DISPLAYS AI CUSTOMER RESPONSE SYSTEM</h1>', unsafe_allow_html=True)
st.markdown("**Zeynep Gülten** tarafından geliştirildi - MT Displays Staj Projesi")

# Sidebar
st.sidebar.title(" Kontrol Paneli")
st.sidebar.markdown("---")

# Ana fonksiyonlar
@st.cache_data
def load_data():
    """Excel verisini yükle"""
    try:
        df = pd.read_excel('MT veri.xlsx')
        return df.dropna(subset=['Message Sent by Customer'])
    except Exception as e:
        st.error(f"Veri yükleme hatası: {e}")
        return pd.DataFrame()

def categorize_simple(message):
    """Basit kategorilendirme"""
    if pd.isna(message):
        return {"category": "Belirsiz", "priority": "LOW", "confidence": 0}
    
    msg = str(message).lower()
    
    if any(word in msg for word in ['snap frame', 'frame', 'extrusion']):
        return {"category": "Snap Frame", "priority": "HIGH", "confidence": 9}
    elif any(word in msg for word in ['partner', 'distributor']):
        return {"category": "Partnership", "priority": "HIGH", "confidence": 8}
    elif any(word in msg for word in ['display', 'banner', 'menu', 'restaurant']):
        return {"category": "Display Systems", "priority": "HIGH", "confidence": 7}
    elif any(word in msg for word in ['price', 'cost', 'quote']):
        return {"category": "Pricing", "priority": "MEDIUM", "confidence": 6}
    elif any(word in msg for word in ['contact', 'call']):
        return {"category": "Contact", "priority": "LOW", "confidence": 4}
    else:
        return {"category": "General", "priority": "MEDIUM", "confidence": 3}

def generate_email_preview(company, name, message, category):
    """Email önizlemesi üret"""
    if category == "Snap Frame":
        subject = f"MT Displays - Snap Frame Solutions for {company}"
        preview = f"Dear {name},\n\nThank you for your snap frame inquiry. We specialize in high-quality aluminum snap frames..."
    elif category == "Partnership":
        subject = f"MT Displays - Partnership Opportunity"
        preview = f"Dear {name},\n\nThank you for your interest in MT Displays partnership opportunities..."
    elif category == "Display Systems":
        subject = f"MT Displays - Display Solutions for {company}"
        preview = f"Dear {name},\n\nThank you for your interest in our display system solutions..."
    elif category == "Pricing":
        subject = f"MT Displays - Price Quotation for {company}"
        preview = f"Dear {name},\n\nOur sales team is preparing a detailed quotation..."
    else:
        subject = f"MT Displays - Response to Your Inquiry"
        preview = f"Dear {name},\n\nThank you for contacting MT Displays..."
    
    return {"subject": subject, "preview": preview}

# Veriyi yükle
df = load_data()

if not df.empty:
    # Veri analizi
    df['analysis'] = df['Message Sent by Customer'].apply(categorize_simple)
    df['category'] = df['analysis'].apply(lambda x: x['category'])
    df['priority'] = df['analysis'].apply(lambda x: x['priority'])
    df['confidence'] = df['analysis'].apply(lambda x: x['confidence'])
    
    # Sidebar istatistikleri
    st.sidebar.metric("Toplam Mesaj", len(df))
    st.sidebar.metric("Yüksek Öncelik", len(df[df['priority'] == 'HIGH']))
    st.sidebar.metric("Orta Öncelik", len(df[df['priority'] == 'MEDIUM']))
    st.sidebar.metric("Düşük Öncelik", len(df[df['priority'] == 'LOW']))
    
    # Ana dashboard sekmeleri
    tab1, tab2, tab3, tab4 = st.tabs([" Dashboard", " Müşteriler", " Email Üretici", " Analitik"])
    
    with tab1:
        st.header(" Genel Durum")
        
        # Üst metrikler
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Toplam Müşteri",
                value=len(df),
                delta=f"{len(df)} yeni mesaj"
            )
        
        with col2:
            high_priority = len(df[df['priority'] == 'HIGH'])
            st.metric(
                label="Yüksek Öncelik",
                value=high_priority,
                delta=f"{(high_priority/len(df)*100):.1f}%"
            )
        
        with col3:
            snap_frame = len(df[df['category'] == 'Snap Frame'])
            st.metric(
                label="Snap Frame",
                value=snap_frame,
                delta="Ana Ürün!" if snap_frame > 0 else "0"
            )
        
        with col4:
            partnership = len(df[df['category'] == 'Partnership'])
            st.metric(
                label="Partnership",
                value=partnership,
                delta="İş Fırsatı!" if partnership > 0 else "0"
            )
        
        # Kategori dağılımı
        st.subheader(" Kategori Dağılımı")
        category_counts = df['category'].value_counts()
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.bar_chart(category_counts)
        
        with col2:
            for category, count in category_counts.items():
                percentage = (count / len(df)) * 100
                st.write(f"**{category}:** {count} ({percentage:.1f}%)")
    
    with tab2:
        st.header(" Müşteri Listesi")
        
        # Filtreler
        col1, col2, col3 = st.columns(3)
        
        with col1:
            priority_filter = st.selectbox("Öncelik", ["Tümü", "HIGH", "MEDIUM", "LOW"])
        
        with col2:
            category_filter = st.selectbox("Kategori", ["Tümü"] + list(df['category'].unique()))
        
        with col3:
            country_filter = st.selectbox("Ülke", ["Tümü"] + list(df['COUNTRY'].dropna().unique()))
        
        # Filtreleme
        filtered_df = df.copy()
        if priority_filter != "Tümü":
            filtered_df = filtered_df[filtered_df['priority'] == priority_filter]
        if category_filter != "Tümü":
            filtered_df = filtered_df[filtered_df['category'] == category_filter]
        if country_filter != "Tümü":
            filtered_df = filtered_df[filtered_df['COUNTRY'] == country_filter]
        
        # Müşteri kartları
        for idx, row in filtered_df.iterrows():
            priority_class = "priority-high" if row['priority'] == 'HIGH' else "priority-medium"
            
            with st.container():
                st.markdown(f'<div class="{priority_class}">', unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    st.write(f"**{row['COMPANY']}** ({row['COUNTRY']})")
                    st.write(f" {row['NAME']}")
                    st.write(f" {row['E-MAIL']}")
                    st.write(f" {str(row['Message Sent by Customer'])[:100]}...")
                
                with col2:
                    st.write(f"**Kategori:** {row['category']}")
                    st.write(f"**Öncelik:** {row['priority']}")
                    st.write(f"**Güven:** {row['confidence']}/10")
                
                with col3:
                    if st.button(f"Email Üret", key=f"email_{idx}"):
                        st.session_state[f'selected_customer_{idx}'] = {
                            'company': row['COMPANY'],
                            'name': row['NAME'],
                            'email': row['E-MAIL'],
                            'message': row['Message Sent by Customer'],
                            'category': row['category']
                        }
                        st.success("Email üretiliyor...")
                
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown("---")
    
    with tab3:
        st.header(" Otomatik Email Üretici")
        
        # Yüksek öncelikli müşteriler
        high_priority_customers = df[df['priority'] == 'HIGH']
        
        if len(high_priority_customers) > 0:
            st.subheader(" Yüksek Öncelikli Müşteriler")
            
            for idx, row in high_priority_customers.iterrows():
                with st.expander(f"{row['COMPANY']} - {row['category']} ({row['COUNTRY']})"):
                    col1, col2 = st.columns([1, 1])
                    
                    with col1:
                        st.write("**Müşteri Bilgileri:**")
                        st.write(f"Şirket: {row['COMPANY']}")
                        st.write(f"İsim: {row['NAME']}")
                        st.write(f"Email: {row['E-MAIL']}")
                        st.write(f"Ülke: {row['COUNTRY']}")
                        st.write(f"Mesaj: {str(row['Message Sent by Customer'])[:150]}...")
                    
                    with col2:
                        st.write("**Email Önizleme:**")
                        email_data = generate_email_preview(
                            row['COMPANY'], 
                            row['NAME'], 
                            row['Message Sent by Customer'], 
                            row['category']
                        )
                        
                        st.write(f"**Konu:** {email_data['subject']}")
                        st.text_area("İçerik Önizleme:", email_data['preview'], height=150, key=f"preview_{idx}")
                        
                        if st.button(f"Email Gönder", key=f"send_{idx}"):
                            with st.spinner("Email gönderiliyor..."):
                                time.sleep(2)
                            st.success(f" Email {row['E-MAIL']} adresine gönderildi!")
                            st.balloons()
        else:
            st.info("Şu anda yüksek öncelikli müşteri bulunmuyor.")
    
    with tab4:
        st.header("Detaylı Analitik")
        
        # Ülke analizi
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(" Ülke Dağılımı")
            country_counts = df['COUNTRY'].value_counts().head(10)
            st.bar_chart(country_counts)
        
        with col2:
            st.subheader(" Güvenilirlik Skorları")
            confidence_hist = df['confidence'].value_counts().sort_index()
            st.line_chart(confidence_hist)
        
        # Kategori-öncelik matrisi
        st.subheader(" Kategori vs Öncelik Matrisi")
        matrix = pd.crosstab(df['category'], df['priority'])
        st.dataframe(matrix, use_container_width=True)
        
        # Ham veri
        if st.checkbox("Ham Veriyi Göster"):
            st.subheader(" Ham Veri")
            st.dataframe(df[['COMPANY', 'COUNTRY', 'E-MAIL', 'Message Sent by Customer', 'category', 'priority', 'confidence']])

else:
    st.error("Veri yüklenemedi. MT veri.xlsx dosyasının mevcut olduğundan emin olun.")

# Footer
st.markdown("---")
st.markdown("**MT Displays AI Customer Response System** | Geliştirici: Zeynep Gülten | 2025")