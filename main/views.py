from django.shortcuts import render
from .models import Product

def contact(request):
    return render(request, 'contact.html')

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def products(request):
    q = request.GET.get('q', '')
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, 'products.html', {'products': products, 'request': request})


def product_detail(request, name):
    products_info = {
        # Flours
        'wheat-flour': {
            'desc': 'Stone-milled wheat flour with a soft texture, perfect for chapatis, rotis, and baking.',
            'price': '₹55 per kg',
            'image': 'https://urbandelight.in/cdn/shop/files/2_fb492171-ce87-4bb9-beb6-7f6e781084d0.jpg?v=1745755636&width=1445',
        },
        'maida': {
            'desc': 'Fine, refined wheat flour (Maida) ideal for breads, sweets, cakes, and bakery items.',
            'price': '₹60 per kg',
            'image': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS-Ms_Vanf6qS0iMGQGEKkFam7K4tQEHB6RSw&s',
        },
        'rice-flour': {
            'desc': 'Finely ground rice flour for crisp dosas, idlis, snacks, and food coatings.',
            'price': '₹48 per kg',
            'image': 'https://capital-brands-llc.imgix.net/2333-homemade-rice-flour-recipe-1632x1088.jpg',
        },
        'besan': {
            'desc': 'Fresh gram flour (Besan) rich in protein, essential for pakoras, sweets, and Indian recipes.',
            'price': '₹75 per kg',
            'image': 'https://urbandelight.in/cdn/shop/files/1_c35142fa-cf2f-4df8-87b5-b163c99de6e2.jpg?v=1745756513',
        },
        'ragi-flour': {
            'desc': 'Nutritious finger millet (Ragi) flour, high in calcium and fiber, ideal for rotis and porridge.',
            'price': '₹50 per kg',
            'image': 'https://himalaya2home.com/cdn/shop/products/Ragi-flour_0fddca18-419d-4737-8af9-6db09a287468_1280x.png?v=1610908228',
        },
        'jowar-flour': {
            'desc': 'Sorghum (Jowar) flour for gluten-free, high-fiber rotis and healthy meals.',
            'price': '₹42 per kg',
            'image': 'https://5.imimg.com/data5/SELLER/Default/2025/6/522785063/ZG/EG/ZL/61583426/loose-jowar-flour-500x500.jpg',
        },
        'bajra-flour': {
            'desc': 'Pearl millet (Bajra) flour for traditional, nutritious rotis and porridges.',
            'price': '₹38 per kg',
            'image': 'https://pipagro.com/cdn/shop/files/bajri-flour.jpg?v=1723974603&width=1445',
        },
        'corn-flour': {
            'desc': 'Fine corn flour (Makka Atta) for rotis, snacks, and baking.',
            'price': '₹64 per kg',
            'image': 'https://food.fnr.sndimg.com/content/dam/images/food/fullset/2023/3/14/corn-flour-in-wooden-bowl.jpg.rend.hgtvcom.1280.1280.85.suffix/1678827982737.webp',
        },
        'multigrain-flour': {
            'desc': 'Healthy multigrain flour blend for tasty, highly nutritious chapatis.',
            'price': '₹70 per kg',
            'image': 'https://hargunagrotech.in/wp-content/uploads/2024/10/Multigrain-Atta-3.jpg',
        },
        'maize-flour': {
            'desc': 'Pure maize flour for makki ki roti and delicious traditional recipes.',
            'price': '₹55 per kg',
            'image': 'https://tiimg.tistatic.com/fp/1/004/306/maize-flour-886.jpg',
        },
        'tapioca-flour': {
            'desc': 'Tapioca flour, gluten-free and perfect for baking and thickening.',
            'price': '₹80 per kg',
            'image': 'https://5.imimg.com/data5/SELLER/Default/2024/4/414700834/DZ/RL/WF/13206567/tapioca-starch-flour.jpg',
        },
        'barley-flour': {
            'desc': 'Barley flour for breads, rotis, and healthy snacks.',
            'price': '₹60 per kg',
            'image': 'https://rotimatic.com/cdn/shop/articles/Barley_Flour.webp?v=1751630118',
        },

        # Oils
        'sunflower-oil': {
            'desc': 'Pure sunflower oil, ideal for frying and everyday cooking, rich in Vitamin E.',
            'price': '₹140 per liter',
            'image': 'https://media.istockphoto.com/id/155284344/photo/sunflower-oil.jpg?s=612x612&w=0&k=20&c=Cr7WLo3oOSNvqUZJoPJ_PHik-l8nBgfwWrMK_DX4EWM=',
        },
        'groundnut-oil': {
            'desc': 'Cold-pressed groundnut oil, flavorful and great for deep frying.',
            'price': '₹185 per liter',
            'image': 'https://consumer-voice.org/wp-content/uploads/2022/02/Groundnut-Oils.jpg',
        },
        'mustard-oil': {
            'desc': 'Strong, aromatic mustard oil, perfect for pickles and North Indian recipes.',
            'price': '₹150 per liter',
            'image': 'https://vibrantliving.in/cdn/shop/files/ColdPressedMustardOil.jpg?v=1731057931&width=2048',
        },
        'coconut-oil': {
            'desc': 'Pure coconut oil, great for cooking and natural hair care.',
            'price': '₹170 per liter',
            'image': 'https://www.greendna.in/cdn/shop/products/coconut-oil_11_640x.jpg?v=1593247466',
        },
        'sesame-oil': {
            'desc': 'Gingelly (Sesame) oil, used for deep flavor in chutneys, salads, and traditional dishes.',
            'price': '₹160 per liter',
            'image': 'https://cdn.shopify.com/s/files/1/0566/6226/1897/files/Sesame_Oil_and_Gingelly_Oil_480x480.jpg?v=1679805304',
        },
        'rice-bran-oil': {
            'desc': 'Healthy rice bran oil, light and suitable for all types of cooking.',
            'price': '₹135 per liter',
            'image': 'https://media.istockphoto.com/id/511887763/photo/rice-bran-oil-in-bottle-glass-and-unmilled-rice.jpg?s=612x612&w=0&k=20&c=Kp--vqlvfL6r0pVNG_j3ijKthknSKmcRBN4G-jrdysU=',
        },
        'soybean-oil': {
            'desc': 'Versatile soybean oil, mild flavor for sautéing and frying.',
            'price': '₹110 per liter',
            'image': 'https://t3.ftcdn.net/jpg/04/79/58/14/360_F_479581483_ob4bcXf3hSnHXfMX6HmJ2OPjxoB3E46I.jpg',
        },
        'olive-oil': {
            'desc': 'Extra virgin olive oil, healthy choice for salads and continental dishes.',
            'price': '₹410 per liter',
            'image': 'https://media.istockphoto.com/id/1206682746/photo/pouring-extra-virgin-olive-oil-in-a-glass-bowl.jpg?s=612x612&w=0&k=20&c=0b9ppVJN0BNyzpLodnhPV8MzNTGY7-9-kteOUIBPxq8=',
        },
        'palm-oil': {
            'desc': 'Palm oil, commonly used for processed foods and frying.',
            'price': '₹90 per liter',
            'image': 'https://www.asianagri.com/wp-content/uploads/2019/11/is-palm-oil-good-for-you.jpg',
        },
        'castor-oil': {
            'desc': 'Non-edible castor oil, typically used for industrial or medicinal purposes.',
            'price': '₹120 per liter',
            'image': 'https://m.media-amazon.com/images/I/71TMFhJOmwL._AC_UF350,350_QL80_.jpg',
        },

        # Grains
        'rice': {
            'desc': 'Premium quality rice, available as raw, parboiled, or Basmati for all meal types.',
            'price': '₹44 per kg',
            'image': 'https://media.istockphoto.com/id/519309790/photo/pile-of-raw-basmati-rice-with-a-spoon.jpg?s=612x612&w=0&k=20&c=A9A87HykypkOo5qLMQm6bZjBQn83NE1NHMppw8-6Tnc=',
        },
        'wheat': {
            'desc': 'Fresh wheat grains, milled daily for superior taste and nutrition.',
            'price': '₹29 per kg',
            'image': 'https://m.media-amazon.com/images/I/71xuH19n5YL._AC_UF1000,1000_QL80_.jpg',
        },
        'oats': {
            'desc': 'Healthy oats for breakfast cereals and cooking, rich in fiber.',
            'price': '₹90 per kg',
            'image': 'https://vibrantliving.in/cdn/shop/files/RolledOats.png?v=1731058453&width=2048',
        },
        'barley': {
            'desc': 'Barley grains - great for soups, breads, and porridge.',
            'price': '₹51 per kg',
            'image': 'https://www.milletmaagicmeal.in/cdn/shop/articles/image2_c45b9f6f-7472-4416-b2eb-8db408e28903.jpg?v=1742807215',
        },
        'millet': {
            'desc': 'Millet variety (Ragi, Jowar, Bajra, Foxtail, etc.) - high in protein and minerals.',
            'price': '₹45 per kg',
            'image': 'https://gramisuperfoods.com/wp-content/webp-express/webp-images/uploads/2023/05/milletsss.jpg.webp',
        },
        'maize': {
            'desc': 'Fresh yellow maize - perfect for flour, snacks, and animal feed.',
            'price': '₹32 per kg',
            'image': 'https://grainhub.co.nz/cdn/shop/articles/maize_7450e6b5-0652-491b-9476-106fa2794f78.jpg?v=1746049194',
        },
        'quinoa': {
            'desc': 'Superfood quinoa, protein-rich and perfect for salads or health foods.',
            'price': '₹260 per kg',
            'image': 'https://img.freepik.com/free-photo/top-view-quinoa-with-wooden-spoon_140725-9086.jpg?semt=ais_hybrid&w=740&q=80',
        },

        # Pulses
        'toor-dal': {
            'desc': 'Toor Dal (Pigeon Pea) - staple for Indian dals and sambhar.',
            'price': '₹98 per kg',
            'image': 'https://png.pngtree.com/png-clipart/20220705/ourmid/pngtree-chana-dal-or-split-chickpeas-in-a-bowl-png-image_5687328.png',
        },
        'chana-dal': {
            'desc': 'Chana Dal (Bengal Gram) - rich in protein, used for curries and snacks.',
            'price': '₹88 per kg',
            'image': 'https://static.vecteezy.com/system/resources/previews/004/876/157/non_2x/black-chickpeas-or-kala-chana-with-chana-dal-pulse-isolated-on-wooden-background-photo.JPG',
        },
        'moong-dal': {
            'desc': 'Moong Dal (Green Gram) - easy to digest and full of nutrients.',
            'price': '₹94 per kg',
            'image': 'https://moonrice.net/wp-content/uploads/2022/07/StovetopMoongDalBlog-1.jpg',
        },
        'urad-dal': {
            'desc': 'Urad Dal (Black Gram) - used for dosa, idli, and rich dals.',
            'price': '₹105 per kg',
            'image': 'https://ifestore.com/wp-content/uploads/2024/03/udid-2.jpg',
        },
        'masoor-dal': {
            'desc': 'Masoor Dal (Red Lentil) - quick to cook, high in iron and protein.',
            'price': '₹80 per kg',
            'image': 'https://healthymiller.com/cdn/shop/files/malkamasoor.png?v=1693908186',
        },
        'rajma': {
            'desc': 'Rajma (Kidney Beans) - hearty and nutritious, great in curries.',
            'price': '₹120 per kg',
            'image': 'https://i0.wp.com/www.pahadigoods.com/wp-content/uploads/2022/02/seeds-16.webp?fit=800%2C900&ssl=1',
        },
        'kabuli-chana': {
            'desc': 'Kabuli Chana (White Chickpeas) - delicious for curries and salads.',
            'price': '₹110 per kg',
            'image': 'https://cdn.shopaccino.com/edible-smart/products/645081_l.jpg?v=615',
        },
        'desi-chana': {
            'desc': 'Desi Chana (Brown Chickpeas) - rich in fiber and protein, used for snacks.',
            'price': '₹94 per kg',
            'image': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRXkRPMFucmL67lF0omm-U3cOeZKIKYXnko6w&s',
        },
        'green-peas': {
            'desc': 'Dry green peas, versatile for curries and rice dishes.',
            'price': '₹68 per kg',
            'image': 'hhttps://cdn-ilbieip.nitrocdn.com/xqwDdPehmVtcySpgjQnaFLFbBZtNqOso/assets/images/optimized/rev-1562a4e/www.harvst.co.uk/wp-content/uploads/2022/05/peas-scaled.jpeg',
        },
        'black-eyed-peas': {
            'desc': 'Black-Eyed Peas (Lobia) - healthy, packed with protein, and tasty in stews.',
            'price': '₹78 per kg',
            'image': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQQNwKWSY9Oum_8OyoZODhYka6La3dev9vxgQ&s',
        },

        # Spices & Powders
        'cumin': {
            'desc': 'Cumin seeds (Jeera) - aromatic and essential for Indian tempering.',
            'price': '₹360 per kg',
            'image': 'https://www.greendna.in/cdn/shop/products/cumin1_1000x.jpg?v=1561041488',
        },
        'mustard-seeds': {
            'desc': 'Mustard seeds - strong and sharp flavor, used in pickles and tempering.',
            'price': '₹110 per kg',
            'image': 'https://static.vecteezy.com/system/resources/thumbnails/005/058/759/small/brown-mustard-seeds-in-wooden-spoon-on-a-textured-background-photo.jpg',
        },
        'fenugreek': {
            'desc': 'Fenugreek seeds - slightly bitter, great for spice blends and digestive health.',
            'price': '₹92 per kg',
            'image': 'https://www.viralspices.com/wp-content/uploads/2025/01/Fenugreek-seeds-624x312.jpg',
        },
        'coriander-seeds': {
            'desc': 'Coriander seeds - sweet, citrusy spice for curries and powders.',
            'price': '₹166 per kg',
            'image': 'https://dakshinspices.com/wp-content/uploads/2024/05/coriandar-seeds.png',
        },
        'fennel': {
            'desc': 'Fennel seeds - sweet flavor, used as mouth freshener and in spice mixes.',
            'price': '₹210 per kg',
            'image': 'https://vibrantliving.in/cdn/shop/files/FennelSeeds.png?v=1731060016&width=2048',
        },
        'cloves': {
            'desc': 'Cloves - strong and aromatic, for curries and spice blends.',
            'price': '₹800 per kg',
            'image': 'https://img.freepik.com/free-photo/pile-dried-natural-cloves-with-wooden-spoon-black-surface_114579-43052.jpg?semt=ais_hybrid&w=740&q=80',
        },
        'cinnamon': {
            'desc': 'Cinnamon sticks - sweet, woody spice for desserts and spicy curries.',
            'price': '₹620 per kg',
            'image': 'https://cdn.britannica.com/07/123107-050-1520881F/bark-Cinnamomum-cassia-plant-spice.jpg',
        },
        'cardamom': {
            'desc': 'Small green cardamom pods - sweet aroma, popular in Indian sweets.',
            'price': '₹1260 per kg',
            'image': 'https://vibrantliving.in/cdn/shop/files/CardamomGreen.png?v=1731059940&width=2048',
        },
        'black-pepper': {
            'desc': 'Whole black peppercorns - pungent and sharp, for gravies and spice mixes.',
            'price': '₹480 per kg',
            'image': 'https://foodcare.in/cdn/shop/files/papper.png?v=1742193637',
        },
        'bay-leaves': {
            'desc': 'Bay leaves - herbal flavor, great for rice and biryanis.',
            'price': '₹200 per kg',
            'image': 'https://c.ndtvimg.com/2024-06/8fgjsa68_bay-leaves_625x300_26_June_24.jpg?im=FeatureCrop,algorithm=dnn,width=1200,height=675',
        },
        'star-anise': {
            'desc': 'Star anise - star-shaped, sweet spice for biryani and masala tea.',
            'price': '₹570 per kg',
            'image': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQWIKWrmPzE7EgZ2erTA61z6qWKGbnDzsEiKw&s',
        },
        'chilli-powder': {
            'desc': 'Red chilli powder - spicy and vibrant, a must-have in every kitchen.',
            'price': '₹210 per kg',
            'image': 'https://static.vecteezy.com/system/resources/thumbnails/019/891/783/small/spice-smoked-paprika-in-the-form-of-powder-in-bowls-and-spoons-photo.jpg',
        },
        'turmeric-powder': {
            'desc': 'Bright yellow turmeric powder with great aroma, antiseptic and flavorful.',
            'price': '₹140 per kg',
            'image': 'https://vibrantliving.in/cdn/shop/files/TurmericPowder.png?v=1731060171&width=2048',
        },
        'coriander-powder': {
            'desc': 'Ground coriander powder, sweet and aromatic for curries and rice dishes.',
            'price': '₹175 per kg',
            'image': 'https://zamaorganics.com/cdn/shop/files/Untitled_design_27.jpg?v=1756906562&width=1080',
        },
        'cumin-powder': {
            'desc': 'Cumin powder - concentrated flavor for curries, masalas, and snacks.',
            'price': '₹370 per kg',
            'image': 'https://static.vecteezy.com/system/resources/thumbnails/024/553/213/small/cumin-seeds-dry-whole-powdered-healthy-aromatic-spice-jeera-photo.JPG',
        },
        'garam-masala': {
            'desc': 'Garam masala blend, aromatic and spicy, elevates Indian cuisine.',
            'price': '₹600 per kg',
            'image': 'https://keralaspicecart.com/wp-content/uploads/2020/10/kerala-spice-cart-garam-masala.jpg',
        },
        'black-pepper-powder': {
            'desc': 'Finely ground black pepper, sharp and pungent for seasoning.',
            'price': '₹520 per kg',
            'image': 'https://elephantrunk.in/cdn/shop/products/BLACK-PEPPER-POWDER_92efaf0f-ca27-4ac7-8159-22dd665e45a5.jpg?v=1585571690',
        },
        'hing': {
            'desc': 'Asafoetida (Hing) - powerful flavor for curries and tempering.',
            'price': '₹2100 per kg',
            'image': 'https://m.media-amazon.com/images/I/51po6P1j4YL._AC_UF894,1000_QL80_.jpg',
        },
        'curry-powder': {
            'desc': 'Curry powder - flavorful blend for Indian and global cooking.',
            'price': '₹180 per kg',
            'image': 'https://www.nonguiltypleasures.com/wp-content/uploads/2023/03/curry-powder-square.jpg',
        },
        'dry-ginger-powder': {
            'desc': 'Dried ginger powder, spicy and great for masalas and teas.',
            'price': '₹360 per kg',
            'image': 'https://m.media-amazon.com/images/I/613gdZIEm2L._AC_UF894,1000_QL80_.jpg',
        },
        'amchur': {
            'desc': 'Amchur (Dry Mango Powder), tangy spice for chutneys and curries.',
            'price': '₹320 per kg',
            'image': 'https://spicehubofindia.com/cdn/shop/files/AamchurPowder.jpg?v=1705567841',
        },
    }
    info = products_info.get(name, {
        'desc': 'No description available yet.',
        'price': 'Contact for price',
        'image': 'https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=600&q=80',
    })
    readable_name = name.replace('-', ' ').title()
    return render(request, 'product_detail.html', {
        'product_name': readable_name,
        'desc': info['desc'],
        'price': info['price'],
        'image': info['image'],
    })
