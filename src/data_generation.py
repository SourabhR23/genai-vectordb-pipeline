import csv, random, json

# DATA
EN = [
    "Flight delayed by 2 hours due to weather. Customer service offered vouchers.",
    "Battery life on this phone is excellent for a full workday.",
    "The hotel room was clean and well-maintained with great city views.",
    "Customer support was quick to resolve my internet connectivity issue.",
    "The laptop is lightweight, fast, and perfect for students."
]

HI = [
    "बस में सफर आरामदायक था पर सीटें थोड़ी छोटी थीं।",
    "यह रेस्तरां स्वादिष्ट व्यंजन प्रदान करता है और स्टाफ मित्रवत है।",
    "सड़क की मरम्मत से यात्रा में देरी हुई।",
    "पार्क में बच्चों ने खूब खेलकूद किया और मज़ा लिया।",
    "इस मोबाइल का कैमरा बेहद शानदार है और तस्वीरें साफ आती हैं।"
]

HINGLISH = [
    "Bike chalane ka maza hi alag hai, pickup zabardast hai!",
    "Movie ka plot thoda slow tha, but songs mast hain.",
    "Yeh product value-for-money hai, recommend karunga.",
    "Weekend trip Goa ka zabardast tha, beaches full vibes de rahe the.",
    "Delivery thodi late thi, lekin packaging aur quality dono top notch hain."
]


# Randomly generate synthetic text data
def synthetic_text(i):
    t = random.choice([EN, HI, HINGLISH])
    text = " ".join(random.choices(t, k=random.choice([1,1,2,3])))

    if random.random() < 0.25:
        text += " " + " ".join(random.choices(EN+HI+HINGLISH, k=2))
    return text

# Generate n records and save to CSV
def generate(n=350, out_csv='data/raw/generated.csv'):
    rows = []
    for i in range(n):
        text = synthetic_text(i)
        rows.append({"id": f"doc_{i:04d}", "text": text})
    # write csv
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["id","text"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Generated {n} records to {out_csv}")

if __name__=='__main__':
    generate(350)

