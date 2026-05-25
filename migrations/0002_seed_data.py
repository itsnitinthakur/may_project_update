from django.db import migrations

PRODUCTS = [
    # Ultrasonic Plastic Welding Machines
    {
        'cat': 'ultrasonic-plastic-welding-machines',
        'name': 'Ultrasonic Plastic Welding Machine 2000W',
        'slug': 'ultrasonic-plastic-welding-machine-2000w',
        'model_number': 'KT-UPW-2000',
        'short_description': 'High-efficiency 2000W ultrasonic plastic welding machine for precision joining of thermoplastic components with PLC touchscreen control.',
        'full_description': """The Kamtronics KT-UPW-2000 Ultrasonic Plastic Welding Machine delivers clean, strong, and hermetic welds at 20 kHz frequency without adhesives or solvents. Ideal for automotive parts, electronics, medical devices, and packaging. Features PLC control with a touchscreen HMI for repeatable results.

Applications: Automotive tail lights & dashboards, Electronic enclosures, Medical device assemblies, Toy manufacturing, Packaging containers.""",
        'specifications': "Power: 2000W | Frequency: 20 kHz | Horn Size: 90×90mm | Welding Area: 150×150mm max | Air Pressure: 0.3–0.7 MPa | Amplitude: 20–100% | Control: PLC + Touchscreen | Weight: 180 kg | Voltage: AC 220V/50Hz",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2023/4/300791723/DM/XM/ZP/9432033/ultrasonic-plastic-welding-machine-500x500.jpg',
        'is_featured': True,
    },
    {
        'cat': 'ultrasonic-plastic-welding-machines',
        'name': 'Ultrasonic Plastic Welding Machine 3200W Heavy Duty',
        'slug': 'ultrasonic-plastic-welding-machine-3200w',
        'model_number': 'KT-UPW-3200',
        'short_description': 'Heavy-duty 3200W dual-head ultrasonic welding machine for large plastic assemblies in automotive and industrial applications.',
        'full_description': """The KT-UPW-3200 is Kamtronics' flagship heavy-duty welding machine with dual-head configuration for large thermoplastic components. Features overload protection, automatic frequency tracking, and digital amplitude control for high-volume production.

Applications: Bumpers & instrument clusters, Large automotive panels, White goods & appliances, Industrial containers.""",
        'specifications': "Power: 3200W | Frequency: 15/20 kHz | Horn Size: 150×150mm | Air Pressure: 0.4–0.8 MPa | Control: PLC + HMI | Welding Modes: Time/Energy/Distance | Weight: 280 kg | Voltage: AC 380V/50Hz",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2023/4/300791723/DM/XM/ZP/9432033/ultrasonic-plastic-welding-machine-500x500.jpg',
        'is_featured': True,
    },
    {
        'cat': 'ultrasonic-plastic-welding-machines',
        'name': 'Ultrasonic Mask Making Machine',
        'slug': 'ultrasonic-mask-making-machine',
        'model_number': 'KT-MMM-500',
        'short_description': 'Fully automatic ultrasonic mask making machine for N95, surgical, and dust masks with hole punching and edge sealing.',
        'full_description': """The KT-MMM-500 is a fully automatic ultrasonic mask manufacturing machine handling feeding, hole punching, breather valve installation, edge sealing and finished cutting in one continuous process.

Produces 40–60 masks per minute with generator overload protection system for stable, high-output production.""",
        'specifications': "Production Speed: 40–60 pcs/min | Mask Type: N95/Surgical/Dust | Layers: 3–5 | Power: 1500W | Voltage: AC 220V | Weight: 320 kg | Dimensions: 3500×800×1600mm",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2022/1/VF/LN/QK/9432033/ultrasonic-mask-making-machine-500x500.jpg',
        'is_featured': True,
    },
    # Ultrasonic Spare Parts
    {
        'cat': 'ultrasonic-spare-parts',
        'name': 'Ultrasonic Booster (Amplitude Amplifier)',
        'slug': 'ultrasonic-booster',
        'model_number': 'KT-UB-20',
        'short_description': 'Titanium alloy ultrasonic booster for amplifying vibration amplitude. Available in 1:1 to 1:2.5 gain ratios for all frequencies.',
        'full_description': """The Kamtronics Ultrasonic Booster amplifies vibration from the converter to the horn. Manufactured from high-grade titanium alloy for excellent fatigue resistance. Available in multiple gain ratios (1:1, 1:1.5, 1:2, 1:2.5) for 15/20/35/40 kHz systems.""",
        'specifications': "Frequency: 15/20/35/40 kHz | Material: Titanium Alloy / Aluminium Alloy | Gain Ratio: 1:1, 1:1.5, 1:2, 1:2.5 | Max Power: 3000W | Finish: Mirror Polished",
        'image_url': 'https://cpimg.tistatic.com/07193199/b/4/Ultrasonic-Booster.png',
        'is_featured': False,
    },
    {
        'cat': 'ultrasonic-spare-parts',
        'name': 'Ultrasonic Transducer (Converter)',
        'slug': 'ultrasonic-transducer',
        'model_number': 'KT-UT-20',
        'short_description': 'High-efficiency piezoelectric ultrasonic transducer converting electrical energy to mechanical vibration. For 15–40 kHz welding systems.',
        'full_description': """The Kamtronics Ultrasonic Transducer uses PZT-4/PZT-8 piezoelectric ceramic elements for high energy conversion efficiency and long service life. Compatible with all standard ultrasonic welding, cutting, and sewing systems.""",
        'specifications': "Frequency: 15/20/28/40 kHz | Ceramic: PZT-4/PZT-8 | Power: 500W–3000W | Impedance: <10Ω at resonance | Connector: Standard aviation plug | Max Temp: 60°C",
        'image_url': 'https://cpimg.tistatic.com/07193273/b/4/Ultrasonic-Transducer.png',
        'is_featured': False,
    },
    {
        'cat': 'ultrasonic-spare-parts',
        'name': 'Ultrasonic Frequency Generator Box',
        'slug': 'ultrasonic-frequency-generator-box',
        'model_number': 'KT-GEN-2000',
        'short_description': 'Digital ultrasonic frequency generator with auto-frequency tracking, amplitude adjustment 10–100%, and full protection circuits.',
        'full_description': """The Kamtronics Ultrasonic Frequency Generator Box powers the transducer with stable high-frequency electrical signals. Features auto-frequency tracking to maintain resonance under changing loads, with full protection against overload, over-temperature, and short-circuit.""",
        'specifications': "Input: AC 220V±10%/50-60Hz | Power Options: 500/1000/1500/2000W | Frequency: 15–40 kHz | Amplitude: 10–100% digital | Protection: Overload/Over-temp/Short-circuit | Display: Digital LCD",
        'image_url': 'https://cpimg.tistatic.com/07193244/b/4/Ultrasonic-Frequency-Generator-Box.png',
        'is_featured': True,
    },
    {
        'cat': 'ultrasonic-spare-parts',
        'name': 'Ultrasonic Horn (Sonotrode) - Custom',
        'slug': 'ultrasonic-horn-sonotrode',
        'model_number': 'KT-HORN-T',
        'short_description': 'FEA-designed titanium ultrasonic horns for welding, cutting, and sealing. Custom profiles available — flat, stepped, contoured, blade.',
        'full_description': """Kamtronics manufactures custom ultrasonic horns using FEA simulation for optimal performance. Precision-machined in titanium alloy Ti6Al4V or aluminium 7075. Available in flat, stepped, contoured, blade and custom profiles for welding, cutting, food processing and lace cutting applications.""",
        'specifications': "Materials: Ti6Al4V / Al7075 | Frequency: 15/20/28/35/40 kHz | Max Amplitude: 80 microns | Finish: Chrome/Mirror Polish | Design: FEA Simulation | Lead Time: 5–10 working days",
        'image_url': 'https://cpimg.tistatic.com/07193252/b/4/Ultrasonic-Horn.png',
        'is_featured': False,
    },
    {
        'cat': 'ultrasonic-spare-parts',
        'name': 'Ultrasonic Cutting Horn',
        'slug': 'ultrasonic-cutting-horn',
        'model_number': 'KT-CH-20',
        'short_description': 'Precision ultrasonic cutting horn for clean, sealed cuts in plastic, rubber, food products, and technical textiles.',
        'full_description': """The Kamtronics Ultrasonic Cutting Horn delivers precise, clean cuts in plastic, rubber, food items (cheese, bread, confectionery), and synthetic textiles. The ultrasonic vibration ensures no material sticking and a smooth sealed cut edge.""",
        'specifications': "Frequency: 20/28/35 kHz | Material: Titanium Alloy | Blade Profile: Straight/Curved/Custom | Max Power: 1500W | Amplitude: Up to 60 microns | Applications: Food, Plastic, Rubber, Textile",
        'image_url': 'https://cpimg.tistatic.com/07193233/b/4/Ultrasonic-cutting-horn.png',
        'is_featured': False,
    },
    # Ultrasonic Sewing Machines
    {
        'cat': 'ultrasonic-sewing-machines',
        'name': 'Ultrasonic Sewing Machine (Fabric Bonding)',
        'slug': 'ultrasonic-sewing-machine',
        'model_number': 'KT-USM-20',
        'short_description': 'Industrial ultrasonic sewing machine for bonding non-woven, synthetic and technical fabrics — no thread, no needles, no adhesives.',
        'full_description': """The Kamtronics Ultrasonic Sewing Machine uses high-frequency vibrations to create strong, clean seams in synthetic and non-woven fabrics. Widely used for non-woven bags, medical gowns, protective apparel, filters, and automotive interiors. Customizable wheel patterns available.""",
        'specifications': "Frequency: 20 kHz | Power: 800–2000W | Sewing Width: 5–50mm | Max Speed: 12 m/min | Wheel Patterns: Diamond/Wave/Line/Custom | Material: Non-woven, PP, PE, Polyester | Voltage: AC 220V | Weight: 75 kg",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2021/5/KN/OM/WM/9432033/ultrasonic-sewing-machine-500x500.jpg',
        'is_featured': True,
    },
    {
        'cat': 'ultrasonic-sewing-machines',
        'name': 'Ultrasonic Lace Cutting Machine',
        'slug': 'ultrasonic-lace-cutting-machine',
        'model_number': 'KT-ULC-20',
        'short_description': 'High-speed ultrasonic lace and ribbon cutting machine with sealed, fray-free edges. Ideal for garment trims and label cutting.',
        'full_description': """The KT-ULC-20 cuts and simultaneously seals lace, ribbons, elastic bands and synthetic textiles — producing fray-free edges without heat marks. Perfect for garment trimmings, label cutting, ribbon manufacturing, and lingerie production.""",
        'specifications': "Frequency: 28/35 kHz | Power: 500–1000W | Cutting Speed: Up to 20 m/min | Max Width: 250mm | Blade: Titanium Alloy, custom profile | Edge Quality: Sealed, fray-free | Voltage: AC 220V | Weight: 45 kg",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2021/5/KN/OM/WM/9432033/ultrasonic-sewing-machine-500x500.jpg',
        'is_featured': False,
    },
    # Non-Woven Bag Making Machines
    {
        'cat': 'non-woven-bag-making-machines',
        'name': 'Non-Woven D-Cut Bag Making Machine',
        'slug': 'non-woven-d-cut-bag-making-machine',
        'model_number': 'KT-NW-DCT',
        'short_description': 'Fully automatic high-speed D-cut non-woven bag making machine producing 40–80 bags/min from PP spunbond fabric.',
        'full_description': """The KT-NW-DCT handles cutting, folding, sealing, and handle punching in one continuous automated process. Ideal for grocery bags, garment bags, promotional bags, and retail carry bags. Handles PP spunbond fabric from 40–120 GSM.""",
        'specifications': "Speed: 40–80 bags/min | Bag Width: 15–45cm | Bag Length: 20–60cm | Handle Dia: 3–5cm | Material: PP Spunbond 40–120 GSM | Sealing: Ultrasonic/Hot-knife | Power: 3.5 kW | Voltage: AC 380V/3-phase | Weight: 550 kg",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2021/9/IJ/ZQ/FU/9432033/non-woven-bag-making-machine-500x500.jpg',
        'is_featured': True,
    },
    {
        'cat': 'non-woven-bag-making-machines',
        'name': 'Non-Woven W-Cut Bag Making Machine',
        'slug': 'non-woven-w-cut-bag-making-machine',
        'model_number': 'KT-NW-WCT',
        'short_description': 'Automatic W-cut non-woven shopping bag making machine with ultrasonic sealing and handle loop attachment.',
        'full_description': """The KT-NW-WCT produces W-cut (flat handle) non-woven bags with automatic ultrasonic sealing and loop handle attachment. Designed for high-speed production of supermarket and retail shopping bags from PP spunbond fabric.""",
        'specifications': "Speed: 30–60 bags/min | Bag Width: 20–50cm | Bag Length: 25–70cm | Handle: Loop/Flat | Material: PP Spunbond 50–150 GSM | Power: 4.0 kW | Voltage: AC 380V/3-phase | Weight: 620 kg",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2021/9/IJ/ZQ/FU/9432033/non-woven-bag-making-machine-500x500.jpg',
        'is_featured': False,
    },
    # Spin Welding Machines
    {
        'cat': 'spin-welding-machines',
        'name': 'Spin Welding Machine KT-SWM15',
        'slug': 'spin-welding-machine-kt-swm15',
        'model_number': 'KT-SWM-15',
        'short_description': 'Industrial spin welding machine for circular/cylindrical plastic parts. Ideal for automotive tail lights, fuel filters, and canisters.',
        'full_description': """The KT-SWM-15 uses rotational friction to weld circular thermoplastic components — the preferred method for parts with circular joint interfaces. PLC control with adjustable rotation speed and pneumatic pressure ensures consistent weld quality.

Applications: Tail lights, Fuel filters, Oil canisters, Battery trays, Instrument clusters, Bumpers.""",
        'specifications': "Model: KT-SWM-15 | Power: 2200W | Voltage: AC 380V | Horn Size: 80mm | Rotational Speed: 2200 r/min | Air Pressure: 1–7 bar | Weld Diameter: 20–100mm | Weight: 280 kg",
        'image_url': 'https://5.imimg.com/data5/SELLER/Default/2022/3/DX/UP/QW/9432033/spin-welding-machine-500x500.jpg',
        'is_featured': True,
    },
]

def seed(apps, schema_editor):
    Category = apps.get_model('store', 'Category')
    Product = apps.get_model('store', 'Product')

    cats = {
        'ultrasonic-plastic-welding-machines': Category.objects.create(name='Ultrasonic Plastic Welding Machines', slug='ultrasonic-plastic-welding-machines', description='High-performance ultrasonic plastic welding machines for industrial use.', icon='bi-cpu-fill'),
        'ultrasonic-spare-parts': Category.objects.create(name='Ultrasonic Spare Parts', slug='ultrasonic-spare-parts', description='Genuine spare parts — boosters, transducers, horns, generators.', icon='bi-tools'),
        'ultrasonic-sewing-machines': Category.objects.create(name='Ultrasonic Sewing Machines', slug='ultrasonic-sewing-machines', description='Advanced ultrasonic sewing and lace cutting machines.', icon='bi-scissors'),
        'non-woven-bag-making-machines': Category.objects.create(name='Non-Woven Bag Making Machines', slug='non-woven-bag-making-machines', description='Automated non-woven bag making solutions.', icon='bi-bag-fill'),
        'spin-welding-machines': Category.objects.create(name='Spin Welding Machines', slug='spin-welding-machines', description='Spin welding machines for automotive and industrial applications.', icon='bi-arrow-repeat'),
    }

    for p in PRODUCTS:
        cat_key = p.pop('cat')
        Product.objects.create(category=cats[cat_key], **p)

def unseed(apps, schema_editor):
    apps.get_model('store', 'Category').objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [('store', '0001_initial')]
    operations = [migrations.RunPython(seed, unseed)]
