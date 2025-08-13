import pandas as pd

# Excel dosyasını okuma
try:
    df = pd.read_excel('MT veri.xlsx')
    print("Excel dosyası başarıyla okundu!")
    print(f"Toplam {len(df)} satır, {len(df.columns)} sütun")
    
    # İlk 3 satırı gösterme
    print("\n🔍 İlk 3 satır:")
    print(df.head(3))

    # Sütun isimlerini gösterme 
    print("\nSütun isimleri:")
    for i, col in enumerate(df.columns):
        print(f"{i}: {col}")
        
except FileNotFoundError:
    print("MT veri.xlsx dosyası bulunamadı!")
    print("Dosyayı aynı klasöre koy ve tekrar dene")
except Exception as e:
    print(f"Hata: {e}")