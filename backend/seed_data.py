
from app.database import Base, engine, SessionLocal
from app import models

Base.metadata.create_all(bind=engine)
db = SessionLocal()

PRODUCTS = [
    dict(name="AeroBook Pro 14", category="laptop", brand="AeroTech", price=1299.99, rating=4.6, stock=25,
         description="14-inch ultralight laptop with 16GB RAM and all-day battery.", tags="laptop,ultrabook,work,student"),
    dict(name="AeroBook Air 13", category="laptop", brand="AeroTech", price=899.00, rating=4.3, stock=40,
         description="Affordable 13-inch laptop for everyday tasks.", tags="laptop,budget,student"),
    dict(name="NovaPhone X12", category="smartphone", brand="Nova", price=999.00, rating=4.7, stock=60,
         description="Flagship smartphone with triple camera and 5G.", tags="phone,smartphone,camera,5g"),
    dict(name="NovaPhone Lite", category="smartphone", brand="Nova", price=399.00, rating=4.1, stock=100,
         description="Budget-friendly smartphone with solid battery life.", tags="phone,smartphone,budget"),
    dict(name="SoundWave Pro Headphones", category="headphones", brand="SoundWave", price=249.00, rating=4.5, stock=80,
         description="Noise-cancelling over-ear headphones with 30h battery.", tags="headphones,audio,noise-cancelling"),
    dict(name="SoundWave Buds", category="headphones", brand="SoundWave", price=99.00, rating=4.2, stock=150,
         description="Compact wireless earbuds with charging case.", tags="headphones,earbuds,audio"),
    dict(name="TrailRunner Shoes", category="shoes", brand="Trailix", price=129.99, rating=4.4, stock=70,
         description="Lightweight running shoes with responsive cushioning.", tags="shoes,running,sport"),
    dict(name="UrbanStep Sneakers", category="shoes", brand="Trailix", price=89.99, rating=4.0, stock=90,
         description="Everyday casual sneakers for city life.", tags="shoes,casual,sneakers"),
    dict(name="ChronoFit Watch", category="watch", brand="Chrono", price=199.00, rating=4.3, stock=55,
         description="Fitness smartwatch with heart-rate and sleep tracking.", tags="watch,smartwatch,fitness"),
    dict(name="ChronoLux Watch", category="watch", brand="Chrono", price=349.00, rating=4.6, stock=30,
         description="Premium smartwatch with sapphire glass and titanium case.", tags="watch,smartwatch,premium"),
    dict(name="PixelShot Camera", category="camera", brand="PixelShot", price=749.00, rating=4.5, stock=20,
         description="Mirrorless camera with 24MP sensor, great for beginners.", tags="camera,photography"),
    dict(name="PixelShot Action Cam", category="camera", brand="PixelShot", price=299.00, rating=4.2, stock=45,
         description="Waterproof action camera for sports and travel.", tags="camera,action,travel"),
    dict(name="TabMax 11", category="tablet", brand="TabMax", price=549.00, rating=4.4, stock=35,
         description="11-inch tablet great for drawing and note-taking.", tags="tablet,drawing,student"),
    dict(name="VisionTV 55 4K", category="tv", brand="Vision", price=699.00, rating=4.5, stock=15,
         description="55-inch 4K smart TV with HDR support.", tags="tv,television,4k,smart"),
    dict(name="BassBox Speaker", category="speaker", brand="BassBox", price=79.00, rating=4.1, stock=120,
         description="Portable Bluetooth speaker with deep bass.", tags="speaker,audio,bluetooth,portable"),
    dict(name="KeyPro Mechanical Keyboard", category="keyboard", brand="KeyPro", price=119.00, rating=4.6, stock=60,
         description="Mechanical keyboard with hot-swappable switches.", tags="keyboard,gaming,mechanical"),
    dict(name="GlideMouse Wireless", category="mouse", brand="Glide", price=39.00, rating=4.2, stock=200,
         description="Ergonomic wireless mouse for everyday use.", tags="mouse,wireless,office"),
    dict(name="ViewPoint Monitor 27", category="monitor", brand="ViewPoint", price=289.00, rating=4.4, stock=25,
         description="27-inch QHD monitor with 144Hz refresh rate.", tags="monitor,gaming,qhd"),
    dict(name="CarryAll Backpack", category="backpack", brand="CarryAll", price=59.00, rating=4.3, stock=100,
         description="Durable laptop backpack with USB charging port.", tags="backpack,bag,travel,laptop"),
    dict(name="StormShield Jacket", category="jacket", brand="StormShield", price=149.00, rating=4.5, stock=40,
         description="Waterproof jacket for outdoor adventures.", tags="jacket,outdoor,waterproof"),
]

if db.query(models.Product).count() == 0:
    for p in PRODUCTS:
        db.add(models.Product(**p))
    db.commit()
    print(f"Seeded {len(PRODUCTS)} products.")
else:
    print("Products already exist, skipping seed.")

db.close()
