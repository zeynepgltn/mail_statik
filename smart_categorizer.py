# mt_displays_clean.py - Emoji'siz, temiz versiyon
import pandas as pd

class MTDisplaysCategorizer:
    def __init__(self):
        # MT Displays'e özel kategoriler (emoji'siz)
        self.mt_categories = {
            # ÇERÇEVE ve SNAP FRAME ÜRÜNLERİ (MT'nin ana ürünü)
            'frames_displays': {
                'keywords': ['snap frame', 'frame', 'poster frame', 'display frame', 'aluminum frame', 'extrusion', 'clip frame'],
                'sub_categories': {
                    'snap_frames': ['snap frame', 'snap', 'quick change', 'poster frame'],
                    'custom_frames': ['custom frame', 'special size', 'bespoke frame', '24x36', 'a4', 'a3'],
                    'frame_parts': ['extrusion', 'profile', 'aluminum', 'corner', 'backing']
                }
            },
            
            # STAND ve GÖRÜNTÜLEME SİSTEMLERİ
            'display_systems': {
                'keywords': ['display', 'stand', 'banner stand', 'poster stand', 'menu board', 'info board', 'pavement sign'],
                'sub_categories': {
                    'banner_stands': ['banner stand', 'roll up', 'pull up', 'retractable'],
                    'info_displays': ['info board', 'information stand', 'directory'],
                    'menu_systems': ['menu board', 'restaurant', 'menu display'],
                    'pavement_signs': ['pavement sign', 'sidewalk', 'a-board', 'outdoor']
                }
            },
            
            # FİYAT ve TEKLİF TALEPLERİ
            'pricing_requests': {
                'keywords': ['price', 'pricing', 'cost', 'quote', 'quotation', 'budget', 'rate'],
                'sub_categories': {
                    'bulk_pricing': ['bulk', 'wholesale', 'quantity', 'volume'],
                    'custom_quote': ['custom quote', 'special pricing', 'project quote'],
                    'general_pricing': ['price list', 'catalog price', 'standard pricing']
                }
            },
            
            # DISTRİBÜTÖRLÜK ve İŞ ORTAKLIĞI
            'business_partnership': {
                'keywords': ['distributor', 'dealer', 'partner', 'reseller', 'agent', 'representative'],
                'sub_categories': {
                    'distributorship': ['distributor', 'become distributor', 'distribution rights'],
                    'dealership': ['dealer', 'authorized dealer', 'sales agent'],
                    'partnership': ['partner', 'business partner', 'collaborate']
                }
            },
            
            # İLETİŞİM ve DESTEK
            'contact_support': {
                'keywords': ['contact', 'call', 'support', 'help', 'assistance'],
                'sub_categories': {
                    'urgent_contact': ['urgent', 'asap', 'immediately'],
                    'technical_support': ['technical support', 'installation help', 'setup'],
                    'general_contact': ['contact', 'get in touch', 'call back']
                }
            }
        }
    
    def categorize_message(self, message):
        """Mesajı MT Displays kategorilerine ayır"""
        if pd.isna(message):
            return {"main": "uncategorized", "sub": "unknown", "confidence": 0, "priority": "low"}
        
        msg = str(message).lower()
        scores = {}
        sub_matches = {}
        
        for main_cat, data in self.mt_categories.items():
            score = 0
            matched_subs = []
            
            # Ana kategori kelimeleri
            for keyword in data['keywords']:
                if keyword in msg:
                    # MT'nin ana ürünleri için ekstra puan
                    if main_cat in ['frames_displays', 'display_systems']:
                        score += 5  # Ana ürün kategorileri
                    else:
                        score += 3
            
            # Alt kategori eşleşmeleri
            for sub_cat, sub_keywords in data['sub_categories'].items():
                sub_score = 0
                for sub_keyword in sub_keywords:
                    if sub_keyword in msg:
                        sub_score += 4
                        score += 4
                
                if sub_score > 0:
                    matched_subs.append((sub_cat, sub_score))
            
            scores[main_cat] = score
            sub_matches[main_cat] = matched_subs
        
        # En iyi eşleşme
        if max(scores.values()) == 0:
            return {"main": "general_inquiry", "sub": "unspecified", "confidence": 0, "priority": "medium"}
        
        best_main = max(scores.items(), key=lambda x: x[1])
        main_category = best_main[0]
        confidence = best_main[1]
        
        # Alt kategori
        sub_category = "general"
        if main_category in sub_matches and sub_matches[main_category]:
            sub_category = max(sub_matches[main_category], key=lambda x: x[1])[0]
        
        # Öncelik belirleme
        priority = self._get_priority(main_category, confidence, msg)
        
        return {
            "main": main_category,
            "sub": sub_category,
            "confidence": confidence,
            "priority": priority
        }
    
    def _get_priority(self, category, confidence, message):
        """MT Displays iş önceliğine göre priority belirle"""
        # Yüksek öncelik: Ana ürünler ve yüksek güven
        if category in ['frames_displays', 'display_systems'] and confidence >= 8:
            return "HIGH"
        
        # Yüksek öncelik: İş ortaklığı
        if category == 'business_partnership':
            return "HIGH"
        
        # Orta öncelik: Fiyat talepleri
        if category == 'pricing_requests':
            return "MEDIUM"
        
        # Düşük öncelik: Genel
        return "LOW"

def mt_displays_analysis():
    """MT Displays temiz analiz (emoji'siz)"""
    
    categorizer = MTDisplaysCategorizer()
    df = pd.read_excel('MT veri.xlsx')
    df_clean = df.dropna(subset=['Message Sent by Customer'])
    
    print("MT DISPLAYS - MUSTERI MESAJ ANALIZI")
    print("=" * 60)
    print(f"Toplam musteri mesaji: {len(df_clean)}")
    
    # Mesajları kategorilere ayır
    results = []
    for idx, row in df_clean.iterrows():
        result = categorizer.categorize_message(row['Message Sent by Customer'])
        results.append({
            'company': row['COMPANY'],
            'country': row['COUNTRY'],
            'email': row['E-MAIL'],
            'message': row['Message Sent by Customer'],
            'main_category': result['main'],
            'sub_category': result['sub'],
            'confidence': result['confidence'],
            'priority': result['priority']
        })
    
    results_df = pd.DataFrame(results)
    
    # Öncelik analizi
    print(f"\nIS ONCELIGI DAGILIMI:")
    priority_counts = results_df['priority'].value_counts()
    for priority, count in priority_counts.items():
        percentage = (count / len(results_df)) * 100
        print(f"  {priority}: {count} mesaj ({percentage:.1f}%)")
    
    # Kategori dağılımı
    print(f"\nKATEGORI DAGILIMI:")
    main_counts = results_df['main_category'].value_counts()
    for category, count in main_counts.items():
        percentage = (count / len(results_df)) * 100
        print(f"  {category}: {count} mesaj ({percentage:.1f}%)")
    
    # Yüksek öncelikli müşteriler
    print(f"\nYUKSEK ONCELIKLI MUSTERILER:")
    high_priority = results_df[results_df['priority'] == 'HIGH']
    
    if len(high_priority) > 0:
        for i, (_, row) in enumerate(high_priority.iterrows(), 1):
            print(f"\n  {i}. {row['company']} ({row['country']})")
            print(f"     Email: {row['email']}")
            print(f"     Kategori: {row['main_category']} -> {row['sub_category']}")
            print(f"     Guven Skoru: {row['confidence']}/10")
            print(f"     Mesaj: \"{row['message'][:70]}...\"")
    else:
        print("     Yuksek oncelikli mesaj bulunamadi.")
    
    # Ana ürün talepleri
    frame_requests = results_df[results_df['main_category'] == 'frames_displays']
    if len(frame_requests) > 0:
        print(f"\nANA URUN TALEPLERI (SNAP FRAME/CERCEVE):")
        for _, row in frame_requests.iterrows():
            print(f"  - {row['company']} ({row['country']}): \"{row['message'][:50]}...\"")
    
    return results_df

# Test et
if __name__ == "__main__":
    results = mt_displays_analysis()
    print(f"\n{len(results)} mesaj basariyla analiz edildi!")