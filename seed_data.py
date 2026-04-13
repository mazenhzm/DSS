import pyodbc
from datetime import datetime, timedelta
import random

# إعدادات الاتصال (نفس التي نجحت معك)
conn_str = (
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=.;'
    r'DATABASE=SmartDecisionDS;'
    r'Trusted_Connection=yes;'
)

def seed_database():
    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()

        # 1. إضافة فئات تجريبية
        categories = [('ألبان'), ('معلبات'), ('مخبوزات')]
        for cat in categories:
            cursor.execute("INSERT INTO Categories (CategoryName) VALUES (?)", cat)
        
        # 2. إضافة منتجات تجريبية
        products = [
            ('6281001', 'حليب طازج 1 لتر', 1, 20),
            ('6281002', 'جبنة فيتا 500 جرام', 1, 15),
            ('6281003', 'تونا معلبة', 2, 30),
            ('6281004', 'خبز توست', 3, 10)
        ]
        for prod in products:
            cursor.execute("INSERT INTO Products (Barcode, ProductName, CategoryID, MinStockLevel) VALUES (?, ?, ?, ?)", prod)

        # 3. إضافة شحنات مخزون (Inventory Batches) بتواريخ انتهاء قريبة وبعيدة
        # سنضيف شحنة للحليب تنتهي بعد 3 أيام (لاختبار تنبيه الهوالك لاحقاً)
        cursor.execute("""
            INSERT INTO Inventory_Batches (ProductID, Quantity, ExpiryDate) 
            VALUES (1, 50, ?)""", (datetime.now() + timedelta(days=3)).date())

        # 4. إضافة مبيعات وهمية لآخر 10 أيام (لغرض الفحص الأولي)
        for i in range(10):
            sale_date = datetime.now() - timedelta(days=i)
            # نفترض بيع كميات عشوائية من الحليب كل يوم
            cursor.execute("""
                INSERT INTO Sales (ProductID, QuantitySold, SalePrice, SaleTimestamp)
                VALUES (1, ?, 5.50, ?)""", (random.randint(5, 15), sale_date))

        conn.commit()
        print("تمت تغذية قاعدة البيانات ببيانات تجريبية بنجاح! 🌱")
        conn.close()

    except Exception as e:
        print(f"حدث خطأ أثناء التغذية: {e}")

if __name__ == "__main__":
    seed_database()