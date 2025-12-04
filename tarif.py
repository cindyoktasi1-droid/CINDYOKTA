# tarif.py

def hitung_tarif(jam):
    """
    Aturan:
    - Jam pertama: 5000
    - Jam berikutnya: 3000 per jam
    """
    if jam <= 1:
        return 5000
    else:
        return 5000 + (jam - 1) * 3000