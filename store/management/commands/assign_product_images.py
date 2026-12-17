
import urllib.request
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from store.models import Product


# Curated Unsplash image IDs for the 20 ShopEase products.
# These are representative product/lifestyle photographs.
IMAGE_MAP = {
    "Wireless Headphones": "photo-1505740420928-5e560c06d30e",
    "Smart Watch": "photo-1523275335684-37898b6baf30",
    "Bluetooth Speaker": "photo-1608043152269-423dbba4e7e1",
    "Gaming Mouse": "photo-1527814050087-3793815479db",
    "Mechanical Keyboard": "photo-1587829741301-dc798b83add3",
    "Power Bank": "photo-1609592806596-b43bada2f2a5",
    "USB-C Charger": "photo-1609592806596-b43bada2f2a5",
    "Laptop Stand": "photo-1527443224154-c4a3942d3acf",
    "Casual Sneakers": "photo-1542291026-7eec264c27ff",
    "Classic T-Shirt": "photo-1521572163474-6864f9cf17ab",
    "Denim Jacket": "photo-1543076447-215ad9ba6923",
    "Running Shoes": "photo-1460353581641-37baddab0fa2",
    "Travel Backpack": "photo-1553062407-98eeb64c6a62",
    "Leather Wallet": "photo-1627123424574-724758594e93",
    "Sunglasses": "photo-1511499767150-a48a237f0083",
    "Desk Lamp": "photo-1507473885765-e6ed057f782c",
    "Water Bottle": "photo-1602143407151-7111542de6e8",
    "Coffee Mug": "photo-1514228742587-6b1558fuf",
    "Wall Clock": "photo-1501139083538-0139583c060f",
    "Cushion Set": "photo-1584100936595-c0654b55a2e2",
}


class Command(BaseCommand):
    help = "Assign curated image URLs to ShopEase products."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true")

    def handle(self, *args, **options):
        success = 0
        failed = []

        for name, photo_id in IMAGE_MAP.items():
            try:
                product = Product.objects.get(name=name)

                if product.image and not options["force"]:
                    self.stdout.write(f"Skipped: {name}")
                    continue

                url = (
                    f"https://images.unsplash.com/{photo_id}"
                    "?auto=format&fit=crop&w=900&h=900&q=85"
                )

                request = urllib.request.Request(
                    url,
                    headers={"User-Agent": "Mozilla/5.0"}
                )

                with urllib.request.urlopen(request, timeout=30) as response:
                    image_data = response.read()

                if len(image_data) < 5000:
                    raise ValueError("Image response is too small.")

                filename = name.lower().replace(" ", "-") + ".jpg"

                product.image.save(
                    filename,
                    ContentFile(image_data),
                    save=True
                )

                success += 1
                self.stdout.write(self.style.SUCCESS(f"Assigned: {name}"))

            except Exception as error:
                failed.append(name)
                self.stdout.write(
                    self.style.ERROR(f"Failed: {name} — {error}")
                )

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS(f"Assigned: {success}/20"))

        if failed:
            self.stdout.write(self.style.ERROR("Failed products:"))
            for name in failed:
                self.stdout.write(f"- {name}")
