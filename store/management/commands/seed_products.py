from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = "Add 100 sample products across 8 categories to the store"

    def handle(self, *args, **kwargs):
        products = [
            # 1. Electronics & gadgets (1-15)
            ("Smartphone", "5G smartphone with AMOLED display and fast charging.", 18999, "electronics", 18),
            ("Tablet", "Slim 11-inch HD tablet for study, work, and entertainment.", 15499, "electronics", 12),
            ("Laptop", "Lightweight productivity laptop with SSD storage and long battery.", 45999, "electronics", 8),
            ("Wireless Earbuds", "True wireless earbuds with active noise cancellation.", 1799, "electronics", 25),
            ("Wired Earphones", "Tangle-free wired earphones with rich bass and inline mic.", 499, "electronics", 40),
            ("Smart TV", "43-inch 4K Ultra HD Smart LED TV with built-in apps.", 26999, "electronics", 6),
            ("Webcam", "1080p Full HD USB webcam with auto-focus and dual mics.", 1499, "electronics", 20),
            ("Portable SSD", "1TB high-speed USB-C external solid state drive.", 6499, "electronics", 14),
            ("USB Flash Drive", "64GB USB 3.2 compact metal pen drive.", 549, "electronics", 50),
            ("Wireless Keyboard", "Slim wireless keyboard with quiet scissor-switch keys.", 1299, "electronics", 22),
            ("Computer Monitor", "24-inch Full HD IPS monitor with ultra-thin bezels.", 9999, "electronics", 10),
            ("Gaming Headset", "Over-ear surround sound gaming headset with boom mic.", 2199, "electronics", 16),
            ("Wi-Fi Router", "Dual-band gigabit Wi-Fi 6 router for high-speed coverage.", 2499, "electronics", 15),
            ("Phone Case", "Shockproof matte protective phone cover with raised edges.", 349, "electronics", 45),
            ("Screen Protector", "9H tempered glass screen guard with bubble-free fit.", 249, "electronics", 60),

            # 2. Fashion & clothing (16-30)
            ("Formal Shirt", "Crisp breathable cotton formal shirt for office wear.", 1199, "fashion", 25),
            ("Polo T-Shirt", "Classic pique cotton polo T-shirt with ribbed collar.", 799, "fashion", 30),
            ("Hoodie", "Fleece-lined pullover hoodie for everyday warmth.", 1499, "fashion", 20),
            ("Sweatshirt", "Soft French terry crewneck sweatshirt in modern fit.", 1199, "fashion", 22),
            ("Formal Trousers", "Tailored wrinkle-resistant formal trousers.", 1399, "fashion", 18),
            ("Jeans", "Stretchable slim-fit denim jeans for daily comfort.", 1599, "fashion", 28),
            ("Shorts", "Lightweight cotton chino shorts for casual outings.", 699, "fashion", 32),
            ("Kurta", "Handloom cotton straight kurta for festive and casual wear.", 999, "fashion", 24),
            ("Saree", "Elegant woven silk-blend saree with matching blouse piece.", 2499, "fashion", 14),
            ("Sports T-Shirt", "Quick-dry moisture-wicking athletic T-shirt.", 599, "fashion", 35),
            ("Women's Top", "Chic relaxed-fit casual top with soft drape fabric.", 749, "fashion", 26),
            ("Winter Jacket", "Insulated quilted winter jacket with windproof shell.", 2499, "fashion", 15),
            ("Track Pants", "Tapered athletic track pants with zippered pockets.", 899, "fashion", 28),
            ("Formal Shoes", "Polished derby formal shoes with cushioned insole.", 2199, "fashion", 16),
            ("Flip-Flops", "Lightweight EVA beach and home flip-flops.", 299, "fashion", 45),

            # 3. Footwear & accessories (31-40)
            ("Running Sneakers", "Breathable mesh running sneakers with responsive sole.", 2199, "accessories", 18),
            ("Casual Sandals", "Comfortable strappy casual sandals for daily wear.", 899, "accessories", 22),
            ("Sports Shoes", "High-grip training and sports shoes for gym and turf.", 2399, "accessories", 16),
            ("Loafers", "Slip-on suede loafers for smart casual outfits.", 1499, "accessories", 14),
            ("Ankle Boots", "Rugged lace-up ankle boots with durable rubber outsole.", 2699, "accessories", 12),
            ("Wrist Watch", "Minimalist analog quartz wristwatch with leather strap.", 1799, "accessories", 20),
            ("Smart Band", "Fitness smart band with heart-rate and sleep tracking.", 1499, "accessories", 25),
            ("Leather Belt", "Genuine full-grain leather belt with classic buckle.", 699, "accessories", 30),
            ("Cap", "Adjustable cotton twill baseball cap.", 399, "accessories", 35),
            ("Travel Pouch", "Water-resistant organizer pouch for cables and essentials.", 549, "accessories", 28),

            # 4. Home & kitchen (41-55)
            ("Electric Kettle", "1.5L stainless steel electric kettle with auto shut-off.", 999, "home", 22),
            ("Mixer Grinder", "750W 3-jar mixer grinder for chutneys, spices, and shakes.", 2999, "home", 12),
            ("Air Fryer", "4.5L digital air fryer for oil-free crispy cooking.", 4499, "home", 10),
            ("Microwave Oven", "20L solo microwave oven with defrost and timer.", 5999, "home", 8),
            ("Induction Cooktop", "2000W touch-control induction cooktop with preset menus.", 2199, "home", 14),
            ("Non-Stick Pan", "Granite-coated 24cm non-stick frying pan with glass lid.", 799, "home", 25),
            ("Dinner Set", "18-piece opalware dinner set for modern dining.", 1899, "home", 12),
            ("Storage Containers", "Set of 6 airtight BPA-free kitchen storage jars.", 649, "home", 30),
            ("Water Purifier", "UV+UF compact countertop water purifier.", 6999, "home", 7),
            ("Bedsheet Set", "100% cotton double bedsheet with 2 matching pillow covers.", 1199, "home", 20),
            ("Blanket", "Ultra-soft microfiber all-season comforter blanket.", 1399, "home", 18),
            ("Table Fan", "High-speed compact desk and table fan with oscillation.", 1499, "home", 15),
            ("Wall Mirror", "Round metal-framed decorative wall mirror.", 1299, "home", 12),
            ("Shoe Rack", "4-tier foldable metal shoe organizer rack.", 1099, "home", 16),
            ("Laundry Basket", "Collapsible waterproof fabric laundry hamper.", 549, "home", 24),

            # 5. Beauty & personal care (56-70)
            ("Face Wash", "Gentle foaming face wash for daily deep cleansing.", 249, "beauty", 40),
            ("Moisturizer", "Lightweight hydrating daily moisturizer with hyaluronic acid.", 399, "beauty", 35),
            ("Sunscreen", "SPF 50 PA+++ broad-spectrum matte sunscreen.", 449, "beauty", 32),
            ("Shampoo", "Sulfate-free nourishing shampoo for smooth hair.", 349, "beauty", 30),
            ("Conditioner", "Keratin-rich hair conditioner for frizz control.", 349, "beauty", 28),
            ("Body Lotion", "Deep-moisture shea butter body lotion.", 299, "beauty", 35),
            ("Hair Oil", "Cold-pressed herbal hair oil for root strength.", 279, "beauty", 36),
            ("Perfume", "Long-lasting Eau de Parfum with fresh woody notes.", 999, "beauty", 20),
            ("Hair Dryer", "1800W ionic hair dryer with cool-shot button.", 1199, "beauty", 18),
            ("Electric Trimmer", "Rechargeable waterproof beard and hair trimmer.", 1299, "beauty", 22),
            ("Makeup Kit", "All-in-one everyday makeup palette and brush kit.", 1499, "beauty", 15),
            ("Lip Balm", "Nourishing vitamin-E tinted lip balm.", 199, "beauty", 50),
            ("Face Serum", "10% Vitamin C brightening facial serum.", 599, "beauty", 25),
            ("Hair Straightener", "Ceramic-coated fast-heat hair straightener.", 1399, "beauty", 16),
            ("Beard Grooming Kit", "Complete beard oil, balm, comb, and scissors kit.", 799, "beauty", 20),

            # 6. Sports & fitness (71-80)
            ("Yoga Mat", "6mm anti-slip TPE exercise and yoga mat with strap.", 699, "sports", 28),
            ("Dumbbell Set", "Pair of rubber-coated hex dumbbells for home workouts.", 1499, "sports", 16),
            ("Resistance Bands", "Set of 5 fabric and latex strength resistance bands.", 499, "sports", 30),
            ("Cricket Bat", "Full-size Kashmir willow cricket bat with grip.", 1599, "sports", 14),
            ("Football", "Size 5 hand-stitched waterproof match football.", 799, "sports", 22),
            ("Badminton Racket", "Lightweight graphite badminton racket with cover.", 1199, "sports", 18),
            ("Basketball", "Indoor/outdoor composite leather size 7 basketball.", 899, "sports", 20),
            ("Skipping Rope", "Adjustable ball-bearing speed jump rope.", 299, "sports", 40),
            ("Gym Gloves", "Padded breathable weightlifting gloves with wrist wrap.", 449, "sports", 26),
            ("Sports Water Bottle", "1L leak-proof BPA-free sipper bottle with time markers.", 349, "sports", 35),

            # 7. Books, stationery & office (81-90)
            ("Notebook", "Hardcover A5 ruled journal notebook (200 pages).", 249, "office", 45),
            ("Ball Pen Set", "Pack of 10 smooth-flow 0.7mm ballpoint pens.", 149, "office", 60),
            ("Backpack", "Everyday 25L water-resistant college and work backpack.", 1199, "office", 20),
            ("Desk Organizer", "Multi-compartment mesh metal desk caddy.", 499, "office", 25),
            ("Office Chair", "Ergonomic mesh mid-back swivel office chair.", 5499, "office", 8),
            ("Study Table", "Compact engineered-wood study and computer desk.", 3999, "office", 9),
            ("Table Lamp", "Rechargeable touch-control LED study lamp.", 799, "office", 22),
            ("Whiteboard", "Magnetic 2x3 ft dry-erase whiteboard with markers.", 1099, "office", 14),
            ("Calculator", "Dual-power 12-digit desktop & scientific calculator.", 449, "office", 30),
            ("Laptop Backpack", "Padded 15.6-inch anti-theft laptop backpack with USB port.", 1599, "office", 18),

            # 8. Toys & lifestyle (91-100)
            ("Remote Control Car", "High-speed rechargeable off-road RC stunt car.", 1299, "lifestyle", 16),
            ("Building Blocks", "250-piece creative interlocking building blocks set.", 799, "lifestyle", 22),
            ("Teddy Bear", "Super-soft plush 40cm huggable teddy bear.", 599, "lifestyle", 25),
            ("Board Game", "Classic family strategy board game for 2-6 players.", 699, "lifestyle", 20),
            ("Puzzle Set", "1000-piece scenic jigsaw puzzle for kids and adults.", 449, "lifestyle", 24),
            ("Travel Neck Pillow", "Memory foam ergonomic U-shaped travel pillow.", 549, "lifestyle", 28),
            ("Reusable Shopping Bag", "Foldable heavy-duty eco canvas tote bag.", 199, "lifestyle", 50),
            ("Sunglasses Case", "Hard-shell zippered protective eyewear case.", 249, "lifestyle", 35),
            ("Photo Frame", "Minimalist wooden 8x10 tabletop and wall photo frame.", 399, "lifestyle", 30),
            ("Indoor Plant Pot", "Ceramic self-watering planter pot for indoor plants.", 499, "lifestyle", 26),
        ]

        added = 0
        for name, description, price, category, stock in products:
            _, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    "description": description,
                    "price": price,
                    "category": category,
                    "stock": stock,
                    "image": "",
                }
            )
            if created:
                added += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully added {added} products. Total products: {Product.objects.count()}"
            )
        )
