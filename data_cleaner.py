import pandas as pd
import re

def advanced_data_cleaning():
    """AI eğitimi için veriyi derinlemesine temizleme"""
    
    df = pd.read_excel('MT veri.xlsx')
    original_count = len(df)
    
    print("AI İÇİN VERİ TEMİZLEMEME")
    print("=" * 50)
    print(f"Ham veri: {original_count} kayıt")
    
    # 1. Temel temizleme
    df = df.dropna(subset=['Message Sent by Customer'])
    print(f"Boş mesajlar temizlendi: {len(df)} kaldı")
    
    # 2. Çok kısa mesajları at (5 karakterden az)
    df['message_length'] = df['Message Sent by Customer'].str.len()
    df = df[df['message_length'] >= 5]
    print(f"Çok kısa mesajlar temizlendi: {len(df)} kaldı")
    
    # 3. Anlamsız mesajları at
    meaningless_patterns = [
        r'^\.+$',           # Sadece nokta
        r'^no+$',           # Sadece "no", "noo" 
        r'^yes+$',          # Sadece "yes"
        r'^ok+$',           # Sadece "ok"
        r'^ha+$',           # Sadece "ha", "haa"
        r'^ye+s*$',         # "ye", "yes" varyasyonları
        r'^\W+$',           # Sadece özel karakterler
    ]
    
    for pattern in meaningless_patterns:
        before = len(df)
        df = df[~df['Message Sent by Customer'].str.lower().str.match(pattern, na=False)]
        removed = before - len(df)
        if removed > 0:
            print(f"'{pattern}' pattern'i: {removed} mesaj temizlendi")
    
    # 4. Dil tespiti ve kaliteli mesajları seç
    def classify_message_quality(message):
        """Mesaj kalitesini değerlendir"""
        if pd.isna(message):
            return "poor"
        
        msg = str(message).strip().lower()
        
        # İyi kalite göstergeleri
        good_indicators = [
            len(msg.split()) >= 3,          # En az 3 kelime
            any(char.isalpha() for char in msg),  # En az 1 harf
            len(msg) >= 10,                 # En az 10 karakter
            not msg.startswith(('bom dia', '...', 'regards')),  # Spam başlıklar
        ]
        
        # Mükemmel kalite göstergeleri
        excellent_indicators = [
            any(word in msg for word in ['price', 'product', 'need', 'want', 'looking', 'interested']),
            len(msg) >= 20,
            '?' in msg or '.' in msg,       # Noktalama var
        ]
        
        if sum(excellent_indicators) >= 2:
            return "excellent"
        elif sum(good_indicators) >= 3:
            return "good"
        else:
            return "poor"
    
    # Kalite sınıflandırması
    df['quality'] = df['Message Sent by Customer'].apply(classify_message_quality)
    
    print(f"\nMESAJ KALİTE ANALİZİ:")
    quality_counts = df['quality'].value_counts()
    for quality, count in quality_counts.items():
        print(f"  {quality.upper()}: {count} mesaj")
    
    # 5. Sadece iyi ve mükemmel mesajları tut
    high_quality_df = df[df['quality'].isin(['good', 'excellent'])].copy()
    print(f"\nYüksek kaliteli veri: {len(high_quality_df)} mesaj")
    print(f"Toplam temizlenen: {original_count - len(high_quality_df)} mesaj")
    
    # 6. AI için kategorileri yeniden tanımla
    def smart_categorize(message):
        """Daha akıllı kategorilendirme"""
        if pd.isna(message):
            return "unknown"
        
        msg = str(message).lower()
        
        # Daha spesifik kategoriler
        if any(word in msg for word in ['price', 'cost', 'quote', 'pricing', 'budget', '$']):
            return "pricing_inquiry"
        elif any(word in msg for word in ['snap frame', 'frame', 'display', 'extrusion', 'product']):
            return "product_technical"
        elif any(word in msg for word in ['partner', 'distributor', 'dealer', 'reseller']):
            return "business_partnership"
        elif any(word in msg for word in ['contact', 'call', 'reach', 'phone']):
            return "contact_request"
        elif any(word in msg for word in ['catalog', 'brochure', 'info', 'information']):
            return "information_request"
        else:
            return "general_inquiry"
    
    high_quality_df['ai_category'] = high_quality_df['Message Sent by Customer'].apply(smart_categorize)
    
    print(f"\nAI KATEGORİ DAĞILIMI:")
    ai_categories = high_quality_df['ai_category'].value_counts()
    for category, count in ai_categories.items():
        percentage = (count / len(high_quality_df)) * 100
        print(f"  {category}: {count} mesaj ({percentage:.1f}%)")
    
    # 7. Örnekleri göster
    print(f"\nAI EĞİTİM İÇİN HAZIR ÖRNEKLER:")
    for category in ai_categories.index[:3]:  # İlk 3 kategori
        examples = high_quality_df[high_quality_df['ai_category'] == category].head(2)
        print(f"\n{category.upper()}:")
        for _, row in examples.iterrows():
            company = row['COMPANY'] if pd.notna(row['COMPANY']) else "Unknown"
            message = row['Message Sent by Customer']
            print(f"  • {company}: \"{message[:60]}...\"")
    
    return high_quality_df

# Test et
if __name__ == "__main__":
    ai_ready_data = advanced_data_cleaning()
    print(f"\nAI için {len(ai_ready_data)} kaliteli mesaj hazır!")