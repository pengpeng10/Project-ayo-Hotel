from django.db import models

class Fasilitas(models.Model):
    nama = models.CharField(max_length=100)

    def __str__(self):
        return self.nama

class Hotel(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    address = models.TextField()
    price = models.IntegerField()
    discount_price = models.IntegerField(null=True, blank=True)
    rating = models.FloatField()
    image_url = models.URLField()
    fasilitas = models.ManyToManyField(Fasilitas, blank=True)
    description = models.TextField(default="Deskripsi hotel belum tersedia. Silakan hubungi resepsionis untuk informasi lebih lanjut.")

    def __str__(self):
        return self.name

class FotoHotel(models.Model):
    hotel = models.ForeignKey(Hotel, related_name='galeri_foto', on_delete=models.CASCADE)
    image_url = models.URLField(help_text="Masukkan link gambar/foto hotel")

    def __str__(self):
        return f"Foto tambahan untuk {self.hotel.name}"