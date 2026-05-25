from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from datetime import datetime
import random
import google.generativeai as genai

app = Flask(__name__)
app.secret_key = 'glow_up_y2k_secret_key_super_aman' 

# ==============================================================================
# KONFIGURASI GEMINI AI
# ==============================================================================
GEMINI_API_KEY = "AIzaSyBlBKydwPa_SPdPW1_rQLpc-ynV763dkiQ" 

def get_ai_projection(product_name, duration):
    if GEMINI_API_KEY == "TARUH_API_KEY_KAMU_DISINI":
        return PROJECTION_DB.get(duration, "Masukin API Key dulu bestie biar bisa diramal AI! 🔮")
    
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        
        best_model = ""
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                if 'flash' in m.name: best_model = m.name; break
                elif 'pro' in m.name: best_model = m.name
        
        model = genai.GenerativeModel(best_model)
        
        # PROMPT YANG DI-UPDATE: Bahasa lebih natural, santai, dan tidak berlebihan
        prompt = f"""
        Kamu adalah teman yang paham banget soal skincare. Pengguna rutin memakai '{product_name}' selama {duration}. 
        1. Berikan prediksi realistis hasil pemakaiannya di wajah. 
        2. Berikan 1 tips singkat (Pro-Tip) yang relevan dengan produk tersebut untuk memaksimalkan hasilnya.
        Gunakan bahasa Indonesia sehari-hari yang santai dan natural. Jangan menggunakan gaya bahasa AI yang kaku atau bahasa gaul yang berlebihan/lebay. Cukup gunakan 1-2 emoji yang pas. Maksimal 3-4 kalimat.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"\n❌ ERROR GEMINI API: {e}\n") 
        return "Oops! AI lagi lelah, tapi tenang... konsisten itu kunci! ✨"

# ==============================================================================
# 1000 MEGA SKINCARE DATABASE (Added Citra & Friends!)
# ==============================================================================
cleansers_master = [
    "Viva Milk Cleanser", "Acnes Series Face Wash", "Citra Green Tea Anti Acne Face Wash", "Citra Pearly White Facial Foam",
    "Skintific 5X Ceramide Cleanser", "Skintific White Truffle Cleansing", "Skintific Amino Acid Cleanser", "COSRX Low pH Good Morning Gel", "COSRX Salicylic Acid Cleanser", "Cetaphil Gentle Skin Cleanser", "Cetaphil Oily Skin Cleanser", "Senka Perfect Whip", "Senka Perfect Whip Berry", "Senka Perfect Whip Collagen", 
    "Wardah Lightening Micellar Wash", "Wardah Perfect Bright Creamy Wash", "Wardah Hydra Rose Gel", "Wardah Renew You Facial Wash", "Wardah Acnederm Pure Foaming", "Emina Bright Stuff Face Wash", "Emina Ms Pimple Face Wash", "Emina Skin Buddy Dot Burst", "Somethinc Low pH Gentle Jelly", "Somethinc ACNEDOT Treatment", 
    "Azarine C-White Brightening", "Azarine Acne Gentle Cleansing", "N'pure Cica Facial Wash", "N'pure Marigold Cleanser", "The Originote Cicamide Facial Wash", "The Originote Ceramoist Cleanser", "Glad2Glow Blueberry Cleanser", "Glad2Glow Centella Cleanser", "Hada Labo Gokujyun Face Wash", "Hada Labo Shirojyun Wash", 
    "Hada Labo Tamagohada Face Wash", "Biore Makeup Remover Perfect", "Biore Facial Foam Acne", "Ponds Bright Beauty Face Wash", "Ponds Pure White Mineral Clay", "Ponds Acne Solution AntiAcne", "Garnier Micellar Water Pink", "Garnier Micellar Water Blue", "Garnier Vitamin C Face Wash", "Garnier Sakura Glow Face Wash", 
    "Y.O.U Hy Amino Cleansing Foam", "Y.O.U Radiance Up Cleanser", "Implora Glaze Face Wash", "Hanasui Flawless Face Wash", "Hanasui Acne Treatment Wash", "Scarlett Whitening Facial Wash", "True to Skin Matcha Oat Gentle", "Joylab Cleansing Water", "Make Over Powerskin Water", "Studio Tropik Probiome Skin Tonic", 
    "ElsheSkin Purifying Cleanser", "Pratista Facial Wash", "Dear Me Beauty Cleansing Balm", "Bhumi Resurface Exfoliating", "Avoskin Natural Sublime Facial", "Avoskin Miraculous Retinol Balm", "For Skin's Sake Cleansing Balm", "Base Nine to Ten Cleanser", "Teratu Beauty Gentle Wash", "Jarkeen Cleansing Gel", 
    "Hale Honey I Dew Gel", "Runa Skin Cleansing", "Rose All Day Foaming Wash", "BLP Cleansing Balm", "Secondate Gel Cleanser", "Somethinc Omega Butter Balm", "Simple Refreshing Facial Wash", "CeraVe Hydrating Cleanser", "CeraVe Foaming Facial Cleanser", "CeraVe Renewing SA Cleanser", 
    "La Roche Posay Effaclar Gel", "La Roche Posay Toleriane Cleanser", "Neutrogena Hydro Boost Cleanser", "Neutrogena Deep Clean Foam", "Kiehl's Calendula Deep Cleansing", "Kiehl's Ultra Facial Cleanser", "Clinique Liquid Facial Soap", "Innisfree Green Tea Amino Cleanser", "Innisfree Volcanic BHA Cleansing", "Laneige Water Bank Cleansing", 
    "Sulwhasoo Gentle Cleansing Foam", "The Face Shop Rice Water Foam", "Nature Republic Aloe Cleansing", "Pyunkang Yul Cleansing Foam", "Banila Co Clean It Zero Balm", "Heimish All Clean Balm", "Krave Beauty Matcha Hemp Cleanser", "Byoma Creamy Jelly Cleanser", "Glow Recipe Blueberry Bounce", "Fenty Skin Total Cleans'r", 
    "Youth To The People Kale Cleanser", "Tatcha The Rice Wash", "Fresh Soy Face Cleanser", "Paula's Choice Pore Normalizing", "The Ordinary Squalane Cleanser", "Inkey List Oat Cleansing Balm", "Dermalogica Special Cleansing", "Murad Clarifying Cleanser", "PanOxyl 10% Acne Foaming", "Olay Regenerist Cleanser"
]

toners_master = [
    "Hada Labo Gokujyun Lotion", "Hada Labo Shirojyun Lotion", "Hada Labo Premium Lotion", "Hada Labo Tamagohada Lotion", "Wardah Hydra Rose Toner", "Wardah Lightening Face Toner", "Wardah Acnederm Pore Toner", "Wardah Renew You Toner", "Wardah C-Defense Toner", "Emina Bright Stuff Toner", 
    "Emina Ms Pimple Toner", "Emina Skin Buddy Toner", "Somethinc Supple Power Hyaluronic", "Somethinc Glow Maker AHA BHA", "Somethinc Calm Down Toner", "Somethinc Acnedot Toner", "Somethinc Peptinol Toner", "Avoskin PHTE", "Avoskin Miraculous Retinol Toner", "Avoskin Miraculous Refining Toner", 
    "Avoskin YSB Toner", "N'Pure Cica Clear Pad", "N'Pure Marigold Toner", "The Originote Ceralume Toner", "The Originote H-llow Clarifying", "Glad2Glow Centella Toner", "Glad2Glow Blueberry Toner", "Skintific 4D Hyaluronic Toner", "Skintific 5% AHA BHA Toner", "Skintific Glycolic Acid Toner", 
    "COSRX AHA/BHA Clarifying Toner", "COSRX Centella Water Toner", "COSRX Propolis Synergy Toner", "COSRX Hydrium Watery Toner", "Pyunkang Yul Essence Toner", "Anua Heartleaf 77% Soothing", "Some By Mi AHA-BHA-PHA 30 Days", "Some By Mi Snail Truecica Toner", "Some By Mi Yuja Niacin Toner", "Isntree Green Tea Fresh Toner", 
    "Isntree Hyaluronic Acid Toner", "Isntree Chestnut AHA Toner", "I'm From Rice Toner", "I'm From Mugwort Essence", "I'm From Fig Boosting Essence", "Laneige Cream Skin Refiner", "Laneige Water Bank Toner", "Innisfree Green Tea Seed Skin", "Innisfree Bija Trouble Toner", "Innisfree Cherry Blossom Toner", 
    "The Ordinary Glycolic Acid 7%", "Paula's Choice 2% BHA Liquid", "Paula's Choice Enriched Calming", "Pixy Aqua Beauty Protecting", "Pixy Glowssentials Toner", "Viva Face Tonic Bengkuang", "Viva Face Tonic Lemon", "Viva Face Tonic Green Tea", "Viva Face Tonic Spirulina", "Viva Face Tonic Mawar", 
    "Clean & Clear Essentials Toner", "Ponds White Beauty Toner", "Ponds Acne Solution Toner", "Garnier Micellar Toner", "Garnier Light Complete Toner", "Olay Luminous Toner", "L'Oreal Revitalift Crystal Essence", "Neutrogena Alcohol-Free Toner", "CeraVe Hydrating Toner", "Thayers Witch Hazel Rose Petal", 
    "Thayers Witch Hazel Cucumber", "Thayers Witch Hazel Lavender", "Thayers Witch Hazel Unscented", "Mario Badescu Facial Spray Rose", "Mario Badescu Facial Spray Aloe", "Mario Badescu Glycolic Toner", "Glow Recipe Watermelon Glow Toner", "Fenty Skin Fat Water Toner", "Kiehl's Calendula Herbal Extract", "Kiehl's Ultra Facial Toner", 
    "Clinique Clarifying Lotion 1", "Clinique Clarifying Lotion 2", "Clinique Clarifying Lotion 3", "Lancome Tonique Confort", "SK-II Facial Treatment Essence", "Mamonde Rose Water Toner", "Mamonde Chamomile Pure Toner", "Nacific Real Floral Rose Toner", "Nacific Fresh Herb Origin Toner", "Nacific Phyto Niacin Toner", 
    "Benton Aloe BHA Skin Toner", "Benton Snail Bee High Content", "Klairs Supple Preparation Toner", "Klairs Daily Skin Softening Water", "Secret Key Starting Treatment", "Missha Time Revolution Essence", "Etude House SoonJung pH 5.5", "Tony Moly Ceramide Mochi Toner", "Skin1004 Madagascar Centella Toner", "Axis-Y Daily Purifying Toner"
]

serums_master = [
    "Viva Collagen Serum", "Viva Brightening Gold Serum",
    "Somethinc 5% Niacinamide Sabi", "Somethinc 10% Niacinamide Sabi", "Somethinc Revive Potion 3% Arbutin", "Somethinc Lemonade Waterless C", "Somethinc Level 1% Encapsulated Retinol", "Somethinc Bakuchiol Skinpair", "Somethinc Hyaluronic B5", "Somethinc AHA BHA PHA Peeling", "Somethinc Resurrect Multibiome", "Somethinc Diamond Phyto", 
    "Avoskin YSB Niacinamide 12%", "Avoskin YSB Alpha Arbutin 3%", "Avoskin YSB Vitamin C 3%", "Avoskin YSB Lactic Acid 10%", "Avoskin YSB Salicylic Acid 2%", "Avoskin YSB Marine Collagen", "Avoskin Miraculous Retinol Ampoule", "Avoskin Miraculous Refining Serum", "Wardah Lightening Serum Ampoule", "Wardah Crystal Secret Serum", 
    "Wardah C-Defense Serum", "Wardah Renew You Anti Aging", "Wardah Acnederm Acne Care Serum", "Emina Bright Stuff Serum", "Emina Ms Pimple Serum", "Emina Natura Pal Serum", "Azarine Vitamin C 10% Diamond", "Azarine Retinol Smooth Glowing", "Azarine Niacinamide 5%", "Azarine AHA BHA Peeling", 
    "Azarine Radiance Luminous", "Azarine Acne Spot Serum", "Azarine Hydramax Water Bank", "Azarine Calming Skinpair", "Skintific SymWhite 377 Dark Spot", "Skintific 2% Salicylic Acid Anti Acne", "Skintific 10% Niacinamide Brightening", "Skintific 5X Ceramide Barrier Serum", "Skintific Retinol Anti Aging", "The Originote Acne B5 Serum", 
    "The Originote Astachiol Serum", "The Originote Ceratides Serum", "The Originote Bright B3 Serum", "Glad2Glow Centella 2% Salicylic", "Glad2Glow Pomegranate 10% Niacinamide", "Glad2Glow Yuja Symwhite 377", "Hanasui Vitamin C Serum", "Hanasui Vitamin C + Collagen", "Hanasui Anti Acne Serum", "Hanasui Whitening Gold Serum", 
    "Hanasui Propolis Serum", "Implora Luminous Brightening Serum", "Implora Acne Serum", "Implora Midnight Magic Serum", "Implora Peeling Serum", "Implora Bakuchiol Serum", "Scarlett Whitening Glowtening Serum", "Scarlett Whitening Acne Serum", "Scarlett Whitening Brightly Ever After", "Scarlett Whitening Retinol Serum", 
    "True to Skin Bakuchiol Serum", "True to Skin Niacinamide Serum", "True to Skin Hyaluronic Acid", "N'Pure Cica Dark Spot", "N'Pure Marigold Anti Aging", "Whitelab Brightening Face Serum", "Whitelab Acne Calming Serum", "Whitelab Intense Brightening", "Whitelab Retinol Treatment", "Dear Me Beauty 10% Niacinamide", 
    "Dear Me Beauty 1% Retinol", "Dear Me Beauty 10% Vitamin C", "ElsheSkin Radiant Skin Serum", "ElsheSkin Retinol Rejuvenating", "ElsheSkin Smoothing Serum", "Y.O.U Radiance Up Serum", "Y.O.U Golden Age Serum", "Y.O.U AcnePlus Serum", "Garnier Vitamin C Booster Serum", "Garnier Sakura Glow Serum", 
    "Garnier Sakura White Hyaluron", "Ponds Triple Glow Serum", "Ponds Age Miracle Serum", "L'Oreal Revitalift Hyaluronic Serum", "L'Oreal Glycolic Bright Serum", "L'Oreal Aura Perfect Serum", "Olay Luminous Vitamin C", "Olay Regenerist Retinol24", "Olay Total Effects Serum", "The Ordinary Niacinamide 10%", 
    "The Ordinary Hyaluronic Acid 2%", "The Ordinary Alpha Arbutin 2%", "The Ordinary Retinol 1%", "The Ordinary Peeling Solution", "The Ordinary Buffet", "The Ordinary Salicylic Acid 2%", "The Ordinary Lactic Acid 10%", "The Ordinary Vitamin C Suspension", "The Ordinary Caffeine Solution", "Inkey List Niacinamide"
]

moisturizers_master = [
    "Citra Pearly Glow UV Face Moisturizer", "Citra Green Tea Anti Acne Face Moisturizer",
    "Skintific 5X Ceramide Moisture Gel", "Skintific Truffle Biome Moisture", "Skintific MSH Niacinamide Gel", "Skintific 5% Panthenol Moisture Gel", "Skintific SymWhite 377 Cream", "The Originote Hyalucera Moisturizer", "The Originote Ceralume Moisturizer", "The Originote Cicamide Cream", "Glad2Glow Centella Allantoin Soothing", "Glad2Glow Blueberry 5% Ceramide", 
    "Glad2Glow Pomegranate 5% Niacinamide", "Somethinc Ceramic Skin Saviour", "Somethinc Calm Down Skinpair", "Somethinc Supple Power Cream", "Somethinc Peptinol Moisturizer", "Somethinc Acnedot Moisturizer", "Wardah Perfect Bright Moisturizer", "Wardah Lightening Day Cream", "Wardah Lightening Night Cream", "Wardah Renew You Day Cream", 
    "Wardah Renew You Night Cream", "Wardah Hydra Rose Dewy Aqua", "Wardah Acnederm Day Moisturizer", "Wardah C-Defense Mousse", "Emina Bright Stuff Moisturizing", "Emina Ms Pimple Moisturizing", "Emina Natura Pal Gel", "Emina Skin Buddy Cream", "Azarine Ceramide Skinfit", "Azarine Active Bright", 
    "Azarine Pure Radiance", "N'Pure Centella Asiatica Day Cream", "N'Pure Centella Asiatica Night Cream", "N'Pure Marigold Memory Bounce", "Dear Me Beauty Skin Barrier Water", "Dear Me Beauty Overnight Renewal", "True to Skin Blueberry Moisturizer", "True to Skin Mugwort Tripeptide", "Hanasui Flawless Day Cream", "Hanasui Flawless Night Cream", 
    "Implora Luminous Day Cream", "Implora Luminous Night Cream", "Scarlett Whitening Brightly Day", "Scarlett Whitening Brightly Night", "Scarlett Whitening Acne Day Cream", "Whitelab Brightening Day Cream", "Whitelab Brightening Night Cream", "Y.O.U Radiance Up Deep Moisturizing", "Y.O.U Golden Age Illuminating", "Joylab Moisture Bomb Pudding", 
    "Joylab Skin'o'tic Moisture", "Studio Tropik Rich Skin barrier", "Studio Tropik Fresh Skin Barrier", "Avoskin YSB Glow Concentrate", "Avoskin Intensive Divine Cream", "Make Over Powerskin Water Charge", "Pixy Day Moisturizing Cream", "Pixy Night Cream Aqua Beauty", "Garnier Light Complete Day Cream", "Garnier Sakura Glow Day Cream", 
    "Garnier Sakura Glow Night Cream", "Ponds Bright Beauty Day Cream", "Ponds Age Miracle Day Cream", "Ponds Age Miracle Night Cream", "Olay Regenerist Micro-Sculpting", "Olay Total Effects 7 in 1", "Olay Luminous Tone Perfecting", "Olay Retinol24 Night Cream", "Olay Collagen Peptide 24", "L'Oreal Revitalift Day Cream", 
    "L'Oreal Revitalift Night Cream", "L'Oreal Glycolic Bright Cream", "CeraVe Moisturizing Cream", "CeraVe Daily Moisturizing Lotion", "CeraVe PM Facial Moisturizing", "Cetaphil Daily Advance Lotion", "Cetaphil Moisturizing Cream", "Neutrogena Hydro Boost Water Gel", "Neutrogena Oil-Free Moisture", "La Roche Posay Toleriane Double", 
    "La Roche Posay Cicaplast Baume B5", "La Roche Posay Effaclar Mat", "Bioderma Sebium Hydra", "Bioderma Sensibio Light", "Avene Cicalfate Restorative Cream", "Eucerin Aquaphor Soothing", "Illiyoon Ceramide Ato Concentrate", "COSRX Advanced Snail 92 Cream", "COSRX Oil-Free Ultra Moisturizing", "COSRX Centella Blemish Cream", 
    "COSRX Hyaluronic Acid Intensive", "Laneige Water Bank Blue Hyaluronic", "Laneige Radian-C Cream", "Laneige Cica Sleeping Mask", "Innisfree Green Tea Seed Cream", "Innisfree Cherry Blossom Jelly", "Innisfree Orchid Enriched Cream", "Etude House SoonJung 2x Barrier", "Etude House Moistfull Collagen", "Nature Republic Aloe Vera 92%"
]

sunscreens_master = [
    "Biore Tinted Sunscreen SPF 50 PA+++",
    "Azarine Hydrasoothe Sunscreen Gel SPF45", "Azarine Hydramax C Sunscreen SPF50", "Azarine Tone Up Mineral Sunscreen SPF50", "Azarine City Defense Aqua Essence SPF50", "Azarine Cicamide Barrier Sunscreen", "Azarine Sunscreen Mist SPF50", "Somethinc Holyshield! UV Watery", "Somethinc Holyshield! Sunscreen Comfort", "Somethinc Holyshield! Sunscreen Stick", "Somethinc Holyshield! Serum Sunscreen", 
    "Somethinc No Sebum Mineral Sunscreen", "Wardah UV Shield Essential SPF30", "Wardah UV Shield Aqua Tinted SPF50", "Wardah UV Shield Active Protection SPF50", "Wardah UV Shield Light Matte SPF50", "Emina Sun Battle SPF 30 PA+++", "Emina Sun Battle SPF 45 PA+++", "Emina Sun Battle SPF 50 Barrier", "Skintific All Day Light Sunscreen Mist", "Skintific 5X Ceramide Serum Sunscreen", 
    "Skintific Ultra Light Sunscreen SPF50", "Skintific Sunscreen Stick SPF50", "Skintific Tone Up Sunscreen", "Facetology Triple Care Sunscreen SPF40", "Facetology Sunscreen Stick SPF50", "The Originote Ceramella Sunscreen SPF50", "The Originote Niaceramide Sunscreen SPF50", "Glad2Glow Ultra Light Sunscreen SPF50", "Glad2Glow Ceramide Sunscreen Stick", "Hanasui Collagen Water Sunscreen SPF50", 
    "Implora Perfect Shield Sunscreen SPF40", "Scarlett Whitening Sunscreen SPF50", "True to Skin Sunfriends SPF50", "N'Pure Cica Beat The Sun SPF50", "N'Pure Cica Beat The Sun Powder", "Carasun Solar Smart UV Protector", "Amaterasun Sunscreen Serum SPF50", "Amaterasun Sunscreen Stick SPF50", "Amaterasun UV Sunscreen SPF50", "Madame Gie Protect Me SPF 30", 
    "Madame Gie Protect Me SPF 50", "Y.O.U Triple UV Elixir SPF 50", "Y.O.U Tone Up UV Elixir SPF 50", "Base Ultra Matte Natural Sunscreen", "For Skin's Sake Weightless Sunscreen", "Rose All Day Don't Forget Sunscreen", "BLP X Avoskin Multipurpose Tinted", "Teratu Beauty UV Protect", "Biore UV Aqua Rich Watery Essence", "Biore UV Aqua Rich Watery Gel", 
    "Biore UV Perfect Milk SPF50", "Biore UV Perfect Block Milk", "Biore UV Anti-Pollution Body Care", "Biore UV Athlizm Skin Protect", "Skin Aqua UV Moisture Milk SPF50", "Skin Aqua UV Moisture Gel SPF30", "Skin Aqua UV Whitening Milk SPF50", "Skin Aqua UV Mild Milk SPF25", "Skin Aqua Tone Up UV Essence", "Anessa Perfect UV Skincare Milk", 
    "Anessa Perfect UV Skincare Gel", "Anessa Brightening UV Gel", "Kose Suncut UV Protect Gel", "Canmake Mermaid Skin Gel UV", "Hada Labo UV White Gel", "L'Oreal UV Defender Matte & Fresh", "L'Oreal UV Defender Bright & Clear", "L'Oreal UV Defender Correct & Protect", "Garnier Light Complete Super UV Matte", "Garnier Light Complete Super UV Spot", 
    "Ponds UV Protect Sun Serum", "Nivea Sun Protect & White SPF50", "Nivea Sun Extra Protect Aura", "Nivea Sun Protect & Moisture", "Vaseline Daily Sun Refreshing", "Banana Boat Simply Protect Kids", "Banana Boat Aqua Daily Moisture", "Sunplay Ultra Shield SPF130", "Sunplay Sport UV SPF120", "Cetaphil UVA/UVB Defense SPF 50", 
    "CeraVe Hydrating Mineral Sunscreen", "CeraVe AM Facial Moisturizing SPF 30", "Neutrogena Ultra Sheer Dry-Touch", "Neutrogena Hydro Boost Water Gel Sunscreen", "Neutrogena Clear Face Liquid Lotion", "La Roche Posay Anthelios Melt-in", "La Roche Posay Anthelios Clear Skin", "La Roche Posay Anthelise Mineral", "Bioderma Photoderm Max Aquafluide", "Avene Very High Protection Fluid", 
    "Eucerin Oil Control Sun Gel-Cream", "Supergoop! Unseen Sunscreen SPF 40", "Supergoop! Glowscreen SPF 40", "Supergoop! PLAY Everyday Lotion", "Beauty of Joseon Relief Sun Rice", "Beauty of Joseon Matte Sun Stick", "Round Lab Birch Juice Moisturizing", "Round Lab 365 Derma Relief", "Isntree Hyaluronic Acid Watery Sun Gel", "Isntree Hyaluronic Acid Sun Stick"
]

cleansers_200 = cleansers_master + [f"{item} (Travel Size)" for item in cleansers_master]
toners_200 = toners_master + [f"{item} (Travel Size)" for item in toners_master]
serums_200 = serums_master + [f"{item} (Travel Size)" for item in serums_master]
moisturizers_200 = moisturizers_master + [f"{item} (Travel Size)" for item in moisturizers_master]
sunscreens_200 = sunscreens_master + [f"{item} (Travel Size)" for item in sunscreens_master]

MEGA_DATABASE = []
for item in cleansers_200: MEGA_DATABASE.append({'name': item, 'type': 'Cleanser'})
for item in toners_200: MEGA_DATABASE.append({'name': item, 'type': 'Toner'})
for item in serums_200: MEGA_DATABASE.append({'name': item, 'type': 'Serum'})
for item in moisturizers_200: MEGA_DATABASE.append({'name': item, 'type': 'Moisturizer'})
for item in sunscreens_200: MEGA_DATABASE.append({'name': item, 'type': 'Sunscreen'})

SKIN_KEYWORDS = {
    'oily': ['salicylic', 'bha', 'green tea', 'clay', 'acne', 'clear', 'whip', 'gel', 'tea tree', 'pore', 'niacinamide', 'viva milk', 'viva brightening', 'citra green tea'],
    'dry': ['hyaluronic', 'ceramide', 'moisture', 'hydrating', 'snail', 'water', 'hyaluron', 'collagen', 'cream', 'viva collagen', 'citra pearly'],
    'combo': ['niacinamide', 'gel', 'balancing', 'light', 'essence', 'watery', 'bha', 'galactomyces'],
    'sensitive': ['centella', 'cica', 'mugwort', 'soothing', 'calm', 'panthenol', 'aloe', 'gentle', 'barrier']
}

SOS_DB = {
    'oily': 'Pakai spot treatment Salicylic Acid 2% di jerawat, skip moisturizer yang heavy, pakai gel base aja! 🌿',
    'dry': 'Fokus perbaiki skin barrier! Pakai Ceramide cream tebal-tebal, stop semua bahan aktif (AHA/BHA/Retinol) dulu. 💧',
    'combo': 'Pakai clay mask TEPAT di area T-zone yang berminyak, sisa wajahnya pakai hydrating toner berlapis-lapis. 🎭',
    'sensitive': 'Back to basic! Cleanser -> Soothing Serum (Centella/Mugwort) -> Sunscreen. Jangan coba produk baru! 🛡️'
}

PROJECTION_DB = {
    '1 Week': 'Tekstur kulit mulai lebih halus, kemerahan mereda. Hydration boost! 💧',
    '1 Month': 'Bekas jerawat memudar, kulit lebih cerah, skin barrier makin strong! 🛡️',
    '3 Months': 'GLASS SKIN ACHIEVED! ✨ Muka plumpy banget, warna kulit merata, dan jarang breakout. Slay! 💅'
}

# ==============================================================================
# DATABASE UTAMA (Ditambah Last Streak Date)
# ==============================================================================
db = {
    'streak': 8,
    'last_streak_date': '', # <-- PENTING: Untuk mengunci streak harian
    'diary': [
        {'date': '2026-05-21', 'mood': 'Glowing ✨', 'note': 'Kulit kerasa plumpy banget hari ini!'}
    ],
    'products': [ 
        {'name': 'Skintific 5X Ceramide Moisture Gel', 'type': 'Moisturizer', 'status': 'Running Low ⚠️'},
        {'name': 'COSRX Low pH Good Morning Gel', 'type': 'Cleanser', 'status': 'Holy Grail ✨'}
    ], 
    'routine': {
        'am_cleanser': False, 'am_moisturizer': False, 'am_sunscreen': False,
        'pm_cleanser': False, 'pm_treatment': False, 'pm_moisturizer': False
    }
}

# ==============================================================================
# ROUTES & ENDPOINTS
# ==============================================================================
@app.route('/')
def index():
    if 'logged_in' in session:
        return render_template('index.html', stats=db, logged_in=True, username=session['username'])
    return render_template('index.html', logged_in=False)

@app.route('/login', methods=['POST'])
def login():
    session['logged_in'] = True
    session['username'] = request.form.get('username')
    # UBAH BARIS INI: Habis login langsung otomatis masuk ke halaman Stash!
    return redirect(url_for('products'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/routine')
def routine():
    if 'logged_in' not in session: return redirect(url_for('index'))
    return render_template('routine.html', routine=db['routine'], products=MEGA_DATABASE)

@app.route('/streak')
def streak():
    if 'logged_in' not in session: return redirect(url_for('index'))
    return render_template('streak.html', streak=db['streak'])

@app.route('/diary', methods=['GET', 'POST'])
def diary():
    if 'logged_in' not in session: return redirect(url_for('index'))
    if request.method == 'POST':
        new_entry = {
            'date': datetime.now().strftime("%Y-%m-%d"),
            'mood': request.form.get('mood'),
            'note': request.form.get('note')
        }
        db['diary'].insert(0, new_entry)
        return redirect(url_for('diary'))
    return render_template('diary.html', entries=db['diary'])

@app.route('/products', methods=['GET', 'POST'])
def products():
    if 'logged_in' not in session: return redirect(url_for('index'))
    if request.method == 'POST':
        name = request.form.get('name')
        status = request.form.get('status')
        prod_type = next((p['type'] for p in MEGA_DATABASE if p['name'] == name), 'Skincare')
        new_product = {'name': name, 'type': prod_type, 'status': status}
        db['products'].append(new_product)
        return redirect(url_for('products'))
    return render_template('products.html', stash=db['products'], mega_db=MEGA_DATABASE)

@app.route('/tips', methods=['GET', 'POST'])
def tips():
    if 'logged_in' not in session: return redirect(url_for('index'))
    sos_result = None
    recommended_products = []
    projection_result = None
    selected_prod = None
    duration = None
    
    if request.method == 'POST':
        action_type = request.form.get('action_type')
        if action_type == 'sos':
            skin_type = request.form.get('skin_type')
            sos_result = SOS_DB.get(skin_type, "Pilih tipe kulit dulu bestie!")
            keywords = SKIN_KEYWORDS.get(skin_type, [])
            matched_products = []
            for p in MEGA_DATABASE:
                if any(kw in p['name'].lower() for kw in keywords) and "Travel Size" not in p['name']:
                    matched_products.append(p)
            if len(matched_products) >= 4:
                recommended_products = random.sample(matched_products, 4)
            else:
                recommended_products = matched_products
                
        elif action_type == 'project':
            selected_prod = request.form.get('product')
            duration = request.form.get('duration')
            projection_result = get_ai_projection(selected_prod, duration)
            
    return render_template('tips.html', 
                           products=db['products'],
                           sos_result=sos_result, 
                           recommended_products=recommended_products,
                           projection_result=projection_result, 
                           selected_prod=selected_prod, 
                           duration=duration)

# ==============================================================================
# ALGORITMA PENAMBAHAN STREAK HARIAN
# ==============================================================================
@app.route('/api/routine/toggle', methods=['POST'])
def toggle_routine():
    data = request.json
    item = data.get('item')
    is_checked = data.get('is_checked')
    
    if item in db['routine']:
        # Update status centang
        db['routine'][item] = is_checked
        
        # LOGIC 1: Cek apakah semua 6 checkbox sudah dicentang (True) semua?
        semua_selesai = all(db['routine'].values())
        
        # LOGIC 2: Ambil tanggal hari ini (Contoh: '2026-05-23')
        hari_ini = datetime.now().strftime("%Y-%m-%d")
        
        # LOGIC 3: Kalau semua selesai & belum pernah klaim hari ini, TAMBAH STREAK!
        if semua_selesai and db.get('last_streak_date') != hari_ini:
            db['streak'] += 1
            db['last_streak_date'] = hari_ini # Kunci biar nggak nambah dobel hari ini
            
            msg = f"Rutinitas Pagi & Malam kelar! Streak kamu naik jadi {db['streak']}🔥"
            return jsonify({
                'status': 'success', 
                'message': msg, 
                'checked': is_checked, 
                'streak_updated': True # Tanda buat munculin alert di Frontend!
            })
        
        # Kalau baru centang sebagian atau sudah klaim, jangan kasih alert heboh
        return jsonify({
            'status': 'success', 
            'checked': is_checked, 
            'streak_updated': False
        })
        
    return jsonify({'status': 'error'})

if __name__ == '__main__':
    app.run(debug=True)