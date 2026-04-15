"""
Generate dummy users with real profile images.

Usage:
    cd backend
    python scripts/generate_dummy_users.py
"""
import os
import sys
import random
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
django.setup()

from django.contrib.auth.models import User
from accounts.models import Profile

BANGALORE_AREAS = [
    "Koramangala", "Indiranagar", "HSR Layout", "Whitefield", "JP Nagar",
    "Electronic City", "Jayanagar", "Malleshwaram", "Banashankari", "BTM Layout",
    "Marathahalli", "Hebbal", "Yelahanka", "Rajajinagar", "Basavanagudi",
    "Bellandur", "Sarjapur Road", "Bannerghatta Road", "MG Road", "Brigade Road",
]

PROFILES = [
    # ─── FEMALE PROFILES ───
    {"name": "Aisha", "age": 22, "gender": "female", "photo": "Aisha.jpg",
     "bio": "Coffee addict and sunset chaser. Studying design at NIFT. Let's explore hidden cafes in Koramangala together.",
     "interests": ["Design", "Coffee", "Photography", "Travel"]},
    {"name": "Aishwarya", "age": 24, "gender": "female", "photo": "Aishwarya.jpg",
     "bio": "Classical dancer turned corporate warrior. Bharatanatyam on weekends, Excel sheets on weekdays. Looking for someone who appreciates both.",
     "interests": ["Dance", "Music", "Yoga", "Movies"]},
    {"name": "Amaya", "age": 21, "gender": "female", "photo": "Amaya.jpg",
     "bio": "Psychology student who reads people better than books. Let's grab chai and I'll tell you what your playlist says about you.",
     "interests": ["Psychology", "Music", "Reading", "Chai"]},
    {"name": "Anaga", "age": 23, "gender": "female", "photo": "Anaga.jpg",
     "bio": "Foodie who knows every street food spot in VV Puram. Software developer by day, MasterChef wannabe by night.",
     "interests": ["Cooking", "Street Food", "Coding", "Netflix"]},
    {"name": "Anusha", "age": 25, "gender": "female", "photo": "Anusha.jpg",
     "bio": "Marketing manager who writes poetry on the side. My love language is sharing Spotify playlists and homemade biryani.",
     "interests": ["Poetry", "Marketing", "Cooking", "Music"]},
    {"name": "Anushree", "age": 22, "gender": "female", "photo": "Anushree.jpg",
     "bio": "Architecture student sketching Bangalore's skyline one building at a time. Weekend treks to Nandi Hills are non-negotiable.",
     "interests": ["Architecture", "Sketching", "Trekking", "Photography"]},
    {"name": "Arushi", "age": 23, "gender": "female", "photo": "Arushi.jpg",
     "bio": "Data analyst who loves stargazing. I find patterns in data and constellations. Let's drive to Savandurga on a clear night.",
     "interests": ["Data Science", "Stargazing", "Travel", "Books"]},
    {"name": "Asha", "age": 26, "gender": "female", "photo": "Asha.jpeg",
     "bio": "Yoga instructor at a Jayanagar studio. Early mornings at Lalbagh, evenings teaching asanas. Can you touch your toes?",
     "interests": ["Yoga", "Wellness", "Plants", "Meditation"]},
    {"name": "Asin", "age": 24, "gender": "female", "photo": "Asin.jpg",
     "bio": "Film school graduate making indie short films. I quote Mani Ratnam in conversations and cry during rom-coms. No shame.",
     "interests": ["Cinema", "Photography", "Writing", "Art"]},
    {"name": "Bhoomika", "age": 22, "gender": "female", "photo": "Bhoomika.jpg",
     "bio": "Med student surviving on filter coffee and determination. Looking for someone who won't judge my 3 AM study sessions.",
     "interests": ["Medicine", "Coffee", "Netflix", "Reading"]},
    {"name": "Bubbly", "age": 21, "gender": "female", "photo": "Bubbly.jpg",
     "bio": "Yes, that's my real name and I live up to it! BBA student and part-time dance choreographer. Bollywood is my cardio.",
     "interests": ["Dancing", "Bollywood", "Fitness", "Shopping"]},
    {"name": "Chaithra", "age": 23, "gender": "female", "photo": "Chaithra.jpg",
     "bio": "Carnatic vocalist and software tester. I find bugs in code and beauty in ragas. Sunday mornings are for Sabhas.",
     "interests": ["Carnatic Music", "Singing", "Coding", "Movies"]},
    {"name": "Chitra", "age": 25, "gender": "female", "photo": "Chitra.jpg",
     "bio": "Freelance illustrator with a cat named Idli. I draw comics about Bangalore traffic. Swipe right for cat pics.",
     "interests": ["Illustration", "Comics", "Cats", "Chai"]},
    {"name": "Darshini", "age": 22, "gender": "female", "photo": "Darshini.jpg",
     "bio": "Named after the restaurant chain, obsessed with dosas just as much. CS student at PES. Competitive coder and kathak dancer.",
     "interests": ["Coding", "Kathak", "Gaming", "Dosa"]},
    {"name": "Deepa", "age": 24, "gender": "female", "photo": "Deepa.jpg",
     "bio": "Environmental scientist planting trees across Bangalore. If you can't handle my plant obsession, we won't work out.",
     "interests": ["Environment", "Plants", "Hiking", "Photography"]},
    {"name": "Deepti", "age": 23, "gender": "female", "photo": "Deepti.jpg",
     "bio": "UX designer who loves chai and deep conversations. I redesigned my dating profile 17 times. Perfectionist, clearly.",
     "interests": ["UX Design", "Chai", "Art", "Street Food"]},
    {"name": "Dhanushree", "age": 21, "gender": "female", "photo": "Dhanushree.jpg",
     "bio": "Theatre artist and English lit student. I quote Shakespeare during arguments and Rumi during sunsets. Dramatic? Always.",
     "interests": ["Theatre", "Literature", "Movies", "Poetry"]},
    {"name": "Divya", "age": 24, "gender": "female", "photo": "Divya.jpg",
     "bio": "Fashion designer from Kerala settled in Bangalore. I drape sarees and design streetwear. Take me to Commercial Street.",
     "interests": ["Fashion", "Design", "Shopping", "Cooking"]},
    {"name": "Gomati", "age": 23, "gender": "female", "photo": "Gomati.jpg",
     "bio": "Biotech researcher at IISc. I study cells all day but I'm fun at parties, I promise. Kannada movie buff.",
     "interests": ["Science", "Kannada Cinema", "Reading", "Hiking"]},
    {"name": "Gouthami", "age": 22, "gender": "female", "photo": "Gouthami.jpg",
     "bio": "Content creator with a chai aesthetic Instagram. Fluent in Hindi, English, Kannada, and sarcasm. Bookworm at heart.",
     "interests": ["Writing", "Instagram", "Books", "Chai"]},
    {"name": "Hanitha", "age": 25, "gender": "female", "photo": "Hanitha.jpg",
     "bio": "HR professional who actually likes her job. Salsa dancer on weekends. Looking for a partner who can keep up on the dance floor.",
     "interests": ["Salsa", "HR", "Dancing", "Travel"]},
    {"name": "Kaanu", "age": 22, "gender": "female", "photo": "Kaanu.jpg",
     "bio": "Aspiring chef who experiments with fusion cuisine. My paneer tikka tacos will change your life. Trust me on this one.",
     "interests": ["Cooking", "Food", "Travel", "Music"]},
    {"name": "Kavya", "age": 24, "gender": "female", "photo": "Kavya.jpg",
     "bio": "Lawyer at the Bangalore High Court. I argue for a living but I'll let you win sometimes. Weekends are for old Hindi songs.",
     "interests": ["Law", "Hindi Music", "Coffee", "Badminton"]},
    {"name": "Keerthi", "age": 23, "gender": "female", "photo": "Keerthi.jpg",
     "bio": "Graphic designer and street photographer. I've captured every corner of Cubbon Park. Let's go on a photo walk together.",
     "interests": ["Photography", "Design", "Art", "Travel"]},
    {"name": "Lekhana", "age": 22, "gender": "female", "photo": "lekhana.jpg",
     "bio": "Journalism student at Mount Carmel. I'll interview you on our first date. Just kidding... unless you're interesting enough.",
     "interests": ["Journalism", "Writing", "Politics", "Coffee"]},
    {"name": "Meena", "age": 25, "gender": "female", "photo": "Meena.jpg",
     "bio": "Chartered accountant who paints on weekends. Numbers by day, colors by night. Looking for someone who adds up.",
     "interests": ["Painting", "Finance", "Music", "Yoga"]},
    {"name": "Meghana", "age": 23, "gender": "female", "photo": "Meghana.jpg",
     "bio": "Cloud engineer working remotely from HSR Layout cafes. I've rated every cafe's WiFi. My love language is sharing Netflix passwords.",
     "interests": ["Cloud Tech", "Cafes", "Netflix", "Basketball"]},
    {"name": "Minnal", "age": 21, "gender": "female", "photo": "Minnal.jpg",
     "bio": "My name means lightning and my energy matches. Dance student at Attakkalari. Can go from contemporary to Bollywood in seconds.",
     "interests": ["Dance", "Fitness", "Music", "Movies"]},
    {"name": "Mouna", "age": 24, "gender": "female", "photo": "Mouna.jpg",
     "bio": "Ironic name because I never stop talking. Product manager at a Koramangala startup. Weekend baker and plant mom.",
     "interests": ["Startups", "Baking", "Plants", "Reading"]},
    {"name": "Nandhini", "age": 22, "gender": "female", "photo": "Nandhini.jpg",
     "bio": "BCA student and anime enthusiast. I can recommend you the perfect anime based on your mood. Also makes great filter coffee.",
     "interests": ["Anime", "Gaming", "Coffee", "Coding"]},
    {"name": "Nithya", "age": 23, "gender": "female", "photo": "Nithya.jpg",
     "bio": "Physiotherapist who runs half-marathons. Completed the Bangalore TCS 10K twice. I'll fix your posture and your playlist.",
     "interests": ["Running", "Fitness", "Music", "Health"]},
    {"name": "Pooja", "age": 24, "gender": "female", "photo": "Pooja.jpg",
     "bio": "Software engineer at a Bellandur tech park. I teach machines to learn but can't teach myself to cook. Send recipes.",
     "interests": ["AI", "Machine Learning", "Gaming", "Trekking"]},
    {"name": "Pranitha", "age": 22, "gender": "female", "photo": "Pranitha.jpg",
     "bio": "Dental student with the brightest smile in class (professionally verified). Looking for someone who flosses regularly.",
     "interests": ["Medicine", "Fitness", "Movies", "Cooking"]},
    {"name": "Priya", "age": 23, "gender": "female", "photo": "Priya.jpg",
     "bio": "Chai over coffee, always. Software engineer who paints on weekends. Let's grab filter coffee at Third Wave and debate movies.",
     "interests": ["Painting", "Chai", "Bollywood", "Coding"]},
    {"name": "Rohini", "age": 25, "gender": "female", "photo": "Rohini.jpg",
     "bio": "Travel blogger who's visited 15 states. Currently based in Bangalore, permanently wandering. My suitcase is always half-packed.",
     "interests": ["Travel", "Blogging", "Photography", "Trekking"]},
    {"name": "Roopika", "age": 22, "gender": "female", "photo": "Roopika.jpg",
     "bio": "Classical musician learning Western guitar. The fusion confuses my parents but the music sounds amazing. Trust the process.",
     "interests": ["Music", "Guitar", "Singing", "Coffee"]},
    {"name": "Rukhmini", "age": 24, "gender": "female", "photo": "Rukhmini.jpg",
     "bio": "History nerd who gives unsolicited tours of heritage sites. Take me to Hampi and I'll be yours forever.",
     "interests": ["History", "Travel", "Reading", "Photography"]},
    {"name": "Samyuktha", "age": 23, "gender": "female", "photo": "Samyuktha.jpg",
     "bio": "MBA student at Christ University. Future CEO, current nap enthusiast. I network at parties and binge K-dramas alone.",
     "interests": ["Business", "K-Dramas", "Networking", "Fitness"]},
    {"name": "Sheetal", "age": 25, "gender": "female", "photo": "Sheetal.jpg",
     "bio": "Interior designer transforming Bangalore homes one room at a time. My apartment looks like a Pinterest board. Come see.",
     "interests": ["Interior Design", "Art", "Plants", "Cooking"]},
    {"name": "Shilpa", "age": 24, "gender": "female", "photo": "Shilpa.jpg",
     "bio": "Fitness trainer who can deadlift more than most guys. Also makes the best protein smoothies. Gym dates, anyone?",
     "interests": ["Fitness", "Gym", "Nutrition", "Hiking"]},
    {"name": "Shreaya", "age": 22, "gender": "female", "photo": "Shreaya.jpg",
     "bio": "Music producer making lo-fi beats in my bedroom studio. My neighbors either love me or hate me. No in-between.",
     "interests": ["Music Production", "Lo-fi", "Coffee", "Art"]},
    {"name": "Shwetha", "age": 23, "gender": "female", "photo": "Shwetha.jpg",
     "bio": "School teacher who believes every child is an artist. I make lesson plans fun and my students actually enjoy Monday mornings.",
     "interests": ["Teaching", "Art", "Books", "Yoga"]},
    {"name": "Subhasmitha", "age": 21, "gender": "female", "photo": "Subhasmitha.jpg",
     "bio": "Engineering student by compulsion, photographer by passion. My gallery has more sunset pics than lecture notes.",
     "interests": ["Photography", "Travel", "Music", "Coffee"]},
    {"name": "Sunitha", "age": 26, "gender": "female", "photo": "Sunitha.jpg",
     "bio": "Doctor at Manipal Hospital. Surviving on hospital canteen food and hope. Looking for someone who understands crazy schedules.",
     "interests": ["Medicine", "Reading", "Music", "Cooking"]},
    {"name": "Vasanthi", "age": 23, "gender": "female", "photo": "Vasanthi.jpg",
     "bio": "Organic farmer turned tech startup founder. Building an app to connect farmers with consumers. My hands are always dirty.",
     "interests": ["Farming", "Startups", "Environment", "Cooking"]},
    {"name": "Vedika", "age": 24, "gender": "female", "photo": "Vedika.jpg",
     "bio": "Kathakali performer who also does stand-up comedy. Classical by training, chaotic by nature. Let's catch an open mic.",
     "interests": ["Dance", "Comedy", "Theatre", "Music"]},
    {"name": "Yalina", "age": 22, "gender": "female", "photo": "Yalina.jpg",
     "bio": "Multilingual bookworm who reads in 4 languages. Currently obsessed with Japanese literature. Let's trade book recommendations.",
     "interests": ["Reading", "Languages", "Writing", "Coffee"]},
    {"name": "Sahana", "age": 23, "gender": "female", "photo": "Sahana.avif",
     "bio": "Veena player and computer science student. Ancient melodies meet modern algorithms. My playlists confuse Spotify's AI.",
     "interests": ["Veena", "Music", "Coding", "Meditation"]},
    {"name": "Chaitanya", "age": 25, "gender": "female", "photo": "Chaitanya.jpg",
     "bio": "Fashion designer with a love for traditional sarees and modern aesthetics. Weekends at Chickpet markets hunting for handloom fabrics.",
     "interests": ["Fashion", "Handloom", "Shopping", "Photography"]},

    # ─── MALE PROFILES ───
    {"name": "Anil", "age": 27, "gender": "male", "photo": "Anil.jpg",
     "bio": "Civil engineer building Bangalore's metro. I build infrastructure by day and playlists by night. Know every rooftop bar in town.",
     "interests": ["Engineering", "Music", "Craft Beer", "Travel"]},
    {"name": "Arjun", "age": 25, "gender": "male", "photo": "Arjun.jpg",
     "bio": "Product manager at a Koramangala startup. Weekend cricketer and biryani connoisseur. I know every hidden food spot on Church Street.",
     "interests": ["Cricket", "Startups", "Biryani", "Trekking"]},
    {"name": "Aslam", "age": 24, "gender": "male", "photo": "Aslam.jpg",
     "bio": "Mechanical engineer who restores vintage motorcycles. My garage smells like engine oil and ambition. Let's ride to Coorg.",
     "interests": ["Bikes", "Engineering", "Travel", "Photography"]},
    {"name": "Avinash", "age": 26, "gender": "male", "photo": "Avinash.jpg",
     "bio": "Full-stack developer who plays tabla. Jam sessions in Indiranagar, dosa at MTR. My code compiles on the first try (sometimes).",
     "interests": ["Tabla", "Coding", "Music", "Dosa"]},
    {"name": "Chiranth", "age": 23, "gender": "male", "photo": "Chiranth.jpg",
     "bio": "Graphic designer who makes memes professionally (yes, that's a job). My humor is darker than my morning coffee.",
     "interests": ["Design", "Memes", "Gaming", "Coffee"]},
    {"name": "Darshan", "age": 24, "gender": "male", "photo": "Darshan.jpg",
     "bio": "Data scientist who runs marathons. Completed the Bangalore TCS 10K three times. I'll cook you the best sambar ever.",
     "interests": ["Running", "Data Science", "Cooking", "Photography"]},
    {"name": "Dhruv", "age": 25, "gender": "male", "photo": "Dhruv.jpg",
     "bio": "Architect designing sustainable homes. Weekend guitarist and craft beer enthusiast. I know all the rooftop bars in Koramangala.",
     "interests": ["Architecture", "Guitar", "Craft Beer", "Travel"]},
    {"name": "Hitesh", "age": 27, "gender": "male", "photo": "Hitesh.jpg",
     "bio": "Chef at a Malleshwaram restaurant. I make the best bisi bele bath in Bangalore. My perfect date involves me cooking for you.",
     "interests": ["Cooking", "Food", "Travel", "Cricket"]},
    {"name": "Jay", "age": 24, "gender": "male", "photo": "Jay.png",
     "bio": "Backend developer and amateur stand-up comedian. My code runs, my jokes sometimes don't. Open mic nights are my therapy.",
     "interests": ["Comedy", "Coding", "Stand-up", "Movies"]},
    {"name": "Kiran", "age": 26, "gender": "male", "photo": "Kiran.jpg",
     "bio": "CA turned travel blogger. Left my audit job to explore India. 22 states done, 6 to go. Permanently wandering.",
     "interests": ["Travel", "Blogging", "Photography", "Trekking"]},
    {"name": "Krishna", "age": 25, "gender": "male", "photo": "Krishna.jpg",
     "bio": "Flute player and software engineer. Ancient melodies, modern code. I'll serenade you with classical ragas over filter coffee.",
     "interests": ["Flute", "Music", "Coding", "Coffee"]},
    {"name": "Lohith", "age": 23, "gender": "male", "photo": "Lohith.jpg",
     "bio": "Fitness enthusiast and weekend DJ. I build bridges between genres at Sunday brunch. Catch me spinning in Indiranagar.",
     "interests": ["Music", "DJing", "Fitness", "Brunch"]},
    {"name": "Mayur", "age": 24, "gender": "male", "photo": "Mayur.jpg",
     "bio": "Mobile app developer and weekend cyclist. I ride from Cubbon Park to Nandi Hills before you wake up. Also makes killer chai.",
     "interests": ["Cycling", "App Dev", "Chai", "Fitness"]},
    {"name": "Nandan", "age": 26, "gender": "male", "photo": "Nandan.jpg",
     "bio": "Wildlife photographer who's been to every national park in Karnataka. My Instagram is 90% animals. Swipe right for tiger pics.",
     "interests": ["Wildlife", "Photography", "Travel", "Nature"]},
    {"name": "Nandeesh", "age": 25, "gender": "male", "photo": "Nandeesh.jpg",
     "bio": "Kannada film enthusiast and part-time screenwriter. I can quote every Upendra movie. Looking for my leading lady.",
     "interests": ["Kannada Cinema", "Writing", "Movies", "Cricket"]},
    {"name": "Patidar", "age": 27, "gender": "male", "photo": "Patidar.jpg",
     "bio": "Business owner running a chain of cafes in Bangalore. I've perfected the art of cold brew. Free coffee for my match.",
     "interests": ["Business", "Coffee", "Food", "Travel"]},
    {"name": "Pavan", "age": 24, "gender": "male", "photo": "Pavan.jpg",
     "bio": "ML engineer at a Bellandur tech park. I teach my models to learn but can't teach myself to dance. Help wanted.",
     "interests": ["AI", "Machine Learning", "Gaming", "Trekking"]},
    {"name": "Rajath", "age": 25, "gender": "male", "photo": "Rajath.jpg",
     "bio": "Civil engineer and weekend DJ. I build structures by day and drop beats by night. My transitions are smoother than my pickup lines.",
     "interests": ["Engineering", "DJing", "Music", "Football"]},
    {"name": "Ram", "age": 26, "gender": "male", "photo": "Ram.jpg",
     "bio": "Gym trainer at a Whitefield fitness center. I meal prep on Sundays and hike Skandagiri on weekends. Will spot you in life.",
     "interests": ["Fitness", "Gym", "Hiking", "Nutrition"]},
    {"name": "Rudra", "age": 24, "gender": "male", "photo": "Rudra.jpg",
     "bio": "Drummer in a local rock band. We play gigs at BFlat every month. My rhythm is better than my texting game.",
     "interests": ["Drums", "Rock Music", "Concerts", "Photography"]},
    {"name": "Samson", "age": 25, "gender": "male", "photo": "Samson.jpg",
     "bio": "Basketball player and physiotherapy student. 6'2\" if that matters. I'll teach you a free throw if you teach me to cook.",
     "interests": ["Basketball", "Sports", "Fitness", "Movies"]},
    {"name": "Sandeep", "age": 26, "gender": "male", "photo": "Sandeep.jpg",
     "bio": "DevOps engineer automating everything except his love life. I deploy code and dosas with equal precision.",
     "interests": ["DevOps", "Coding", "Dosa", "Cricket"]},
    {"name": "Sanjith", "age": 23, "gender": "male", "photo": "Sanjith.jpg",
     "bio": "Law student at NLSIU who debates for breakfast. I'll argue your case in court and pick your restaurant for dinner.",
     "interests": ["Law", "Debate", "Reading", "Food"]},
    {"name": "Shahul", "age": 25, "gender": "male", "photo": "Shahul.jpg",
     "bio": "Photographer and coffee roaster. I capture moments and brew perfection. Visit my studio, leave with great pics and great coffee.",
     "interests": ["Photography", "Coffee", "Art", "Travel"]},
    {"name": "Sharath", "age": 24, "gender": "male", "photo": "Sharath.jpg",
     "bio": "State-level badminton player now coaching kids. My smash game is strong, my pun game is stronger.",
     "interests": ["Badminton", "Sports", "Fitness", "Comedy"]},
    {"name": "Shashank", "age": 26, "gender": "male", "photo": "Shashank.jpg",
     "bio": "Aerospace engineer who builds model rockets on weekends. Yes, it's rocket science. No, I won't help you with your physics homework.",
     "interests": ["Aerospace", "Science", "Rockets", "Trekking"]},
    {"name": "Shiv", "age": 25, "gender": "male", "photo": "Shiv.jpg",
     "bio": "Theatre actor and voice-over artist. I have 7 different accents and zero cooking skills. Let's order in and watch plays.",
     "interests": ["Theatre", "Acting", "Voice-over", "Movies"]},
    {"name": "Sujay", "age": 24, "gender": "male", "photo": "Sujay.jpg",
     "bio": "Ethical hacker by profession, chess player by passion. I'll hack your firewall but not your heart. That, you'll give willingly.",
     "interests": ["Cybersecurity", "Chess", "Coding", "Gaming"]},
    {"name": "Supreeth", "age": 27, "gender": "male", "photo": "Supreeth.jpg",
     "bio": "Doctor at Bangalore Baptist Hospital. I fix broken bones and broken playlists. My stethoscope is my best accessory.",
     "interests": ["Medicine", "Music", "Fitness", "Cooking"]},
    {"name": "Vijay", "age": 25, "gender": "male", "photo": "Vijay.jpg",
     "bio": "Mechanical engineer who restores vintage cars. My garage is my happy place. Looking for a co-pilot for weekend road trips.",
     "interests": ["Cars", "Engineering", "Travel", "Photography"]},
    {"name": "Vijeeth", "age": 23, "gender": "male", "photo": "Vijeeth.jpg",
     "bio": "Animation student at Arena. I bring characters to life and my friends say I'm a character myself. Let's watch Studio Ghibli.",
     "interests": ["Animation", "Art", "Anime", "Gaming"]},
    {"name": "Vishag", "age": 24, "gender": "male", "photo": "Vishag.jpg",
     "bio": "Environmental science student with big plans to clean Bellandur Lake. Optimistic, slightly delusional, definitely passionate.",
     "interests": ["Environment", "Science", "Hiking", "Photography"]},
    {"name": "Vishwas", "age": 26, "gender": "male", "photo": "Vishwas.jpg",
     "bio": "Pilot with IndiGo. I'm literally in the clouds half the time. Will fly you to Goa for a weekend getaway. Not joking.",
     "interests": ["Aviation", "Travel", "Fitness", "Photography"]},
    {"name": "Zahid", "age": 25, "gender": "male", "photo": "Zahid.jpg",
     "bio": "Urdu poet and app developer. I write shayari in my commit messages. My code is clean and my couplets are fire.",
     "interests": ["Poetry", "Urdu", "Coding", "Music"]},
]


def create_dummy_users():
    """Create Django users and profiles from profile data."""
    created = 0

    for i, data in enumerate(PROFILES):
        username = f"dummy_{data['name'].lower()}_{i}"
        username = username[:30]

        if User.objects.filter(username=username).exists():
            print(f"  Skipping {username} (already exists)")
            continue

        user = User.objects.create_user(
            username=username,
            email=f"{username}@example.com",
            password="dummypass123"
        )

        photo_path = f"/profiles/{data['photo']}"
        location = random.choice(BANGALORE_AREAS)

        Profile.objects.create(
            user=user,
            name=data['name'],
            age=data['age'],
            gender=data['gender'],
            bio=data.get('bio', ''),
            interests=data.get('interests', []),
            photo_urls=[photo_path],
            location=location,
            is_dummy=True,
        )
        created += 1
        print(f"  Created: {data['name']} ({data['gender']}, {data['age']}) - {location}")

    return created


def main():
    print("=" * 50)
    print("  FlameMatch - Dummy User Generator")
    print("=" * 50)

    existing = Profile.objects.filter(is_dummy=True).count()
    print(f"\nExisting dummy profiles: {existing}")

    # Delete old dummy profiles to replace with new ones
    if existing > 0:
        print(f"Removing {existing} old dummy profiles...")
        old_users = User.objects.filter(profile__is_dummy=True)
        old_users.delete()
        print("Old profiles removed.\n")

    print(f"Generating {len(PROFILES)} new profiles...\n")
    created = create_dummy_users()
    print(f"\nDone! Created {created} dummy users.")
    print(f"Total dummy profiles: {Profile.objects.filter(is_dummy=True).count()}")


if __name__ == '__main__':
    main()
