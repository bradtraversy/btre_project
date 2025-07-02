from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from realtors.models import Realtor
from listings.models import Listing
from contacts.models import Contact
from datetime import timedelta
from django.utils import timezone
import random
from decimal import Decimal

class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')
        
        # Clear existing data (optional)
        self.stdout.write('Clearing existing data...')
        Contact.objects.all().delete()
        Listing.objects.all().delete()
        Realtor.objects.all().delete()
        
        # Create Realtors
        self.stdout.write('Creating realtors...')
        realtors_data = [
            {
                'name': 'John Smith',
                'description': 'Experienced realtor with 15 years in residential sales. Specializes in luxury homes and first-time buyers.',
                'phone': '555-123-4567',
                'email': 'john.smith@realty.com',
                'is_mvp': True,
            },
            {
                'name': 'Sarah Johnson',
                'description': 'Commercial and residential real estate expert. Top performer for 3 consecutive years.',
                'phone': '555-234-5678',
                'email': 'sarah.johnson@realty.com',
                'is_mvp': True,
            },
            {
                'name': 'Mike Davis',
                'description': 'Specializes in investment properties and rental management. Over 200 successful transactions.',
                'phone': '555-345-6789',
                'email': 'mike.davis@realty.com',
                'is_mvp': False,
            },
            {
                'name': 'Emily Wilson',
                'description': 'New to the team but highly motivated. Focus on suburban family homes.',
                'phone': '555-456-7890',
                'email': 'emily.wilson@realty.com',
                'is_mvp': False,
            },
            {
                'name': 'David Brown',
                'description': 'Veteran realtor with expertise in downtown condos and urban properties.',
                'phone': '555-567-8901',
                'email': 'david.brown@realty.com',
                'is_mvp': True,
            }
        ]
        
        realtors = []
        for realtor_data in realtors_data:
            realtor = Realtor.objects.create(
                name=realtor_data['name'],
                description=realtor_data['description'],
                phone=realtor_data['phone'],
                email=realtor_data['email'],
                is_mvp=realtor_data['is_mvp'],
                hire_date=timezone.now() - timedelta(days=random.randint(30, 1095))
            )
            realtors.append(realtor)
        
        # Create Listings
        self.stdout.write('Creating listings...')
        
        # Sample addresses and cities
        addresses = [
            ('123 Oak Street', 'Springfield', 'IL', '62701'),
            ('456 Maple Avenue', 'Chicago', 'IL', '60601'),
            ('789 Pine Road', 'Peoria', 'IL', '61601'),
            ('321 Elm Drive', 'Rockford', 'IL', '61101'),
            ('654 Cedar Lane', 'Aurora', 'IL', '60502'),
            ('987 Birch Court', 'Joliet', 'IL', '60431'),
            ('147 Willow Way', 'Naperville', 'IL', '60540'),
            ('258 Spruce Street', 'Elgin', 'IL', '60120'),
            ('369 Poplar Place', 'Waukegan', 'IL', '60085'),
            ('741 Ash Avenue', 'Cicero', 'IL', '60804'),
            ('852 Hickory Hill', 'Evanston', 'IL', '60201'),
            ('963 Sycamore Square', 'Des Plaines', 'IL', '60016'),
            ('159 Magnolia Manor', 'Schaumburg', 'IL', '60173'),
            ('357 Dogwood Drive', 'Palatine', 'IL', '60067'),
            ('486 Redwood Ridge', 'Arlington Heights', 'IL', '60004')
        ]
        
        property_types = [
            'Beautiful Family Home',
            'Luxury Estate',
            'Cozy Starter Home',
            'Modern Condo',
            'Victorian Charmer',
            'Contemporary Townhouse',
            'Spacious Ranch',
            'Colonial Classic',
            'Urban Loft',
            'Suburban Retreat'
        ]
        
        for i in range(15):
            address_data = random.choice(addresses)
            property_type = random.choice(property_types)
            bedrooms = random.randint(2, 6)
            bathrooms = Decimal(str(random.choice([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0])))
            sqft = random.randint(1200, 4500)
            
            listing = Listing.objects.create(
                realtor=random.choice(realtors),
                title=f"{property_type} in {address_data[1]}",
                address=address_data[0],
                city=address_data[1],
                state=address_data[2],
                zipcode=address_data[3],
                description=f"This {property_type.lower()} features {bedrooms} bedrooms and {bathrooms} bathrooms with {sqft} sq ft of living space. Perfect for families looking for comfort and style. Recently updated with modern amenities and located in a desirable neighborhood.",
                price=random.randint(150000, 850000),
                bedrooms=bedrooms,
                bathrooms=bathrooms,
                garage=random.randint(0, 3),
                sqft=sqft,
                lot_size=Decimal(str(random.uniform(0.1, 2.0))),
                is_published=random.choice([True, True, True, False]),  # 75% published
                list_date=timezone.now() - timedelta(days=random.randint(1, 180))
            )
        
        # Create some sample contacts
        self.stdout.write('Creating sample contacts...')
        
        sample_contacts = [
            {
                'name': 'Alice Cooper',
                'email': 'alice.cooper@email.com',
                'phone': '555-111-2222',
                'message': 'I am interested in this property. Could we schedule a viewing?'
            },
            {
                'name': 'Bob Wilson',
                'email': 'bob.wilson@email.com',
                'phone': '555-333-4444',
                'message': 'What is the neighborhood like? Are there good schools nearby?'
            },
            {
                'name': 'Carol Martinez',
                'email': 'carol.martinez@email.com',
                'phone': '555-555-6666',
                'message': 'Is the price negotiable? I would like to make an offer.'
            },
            {
                'name': 'Dan Thompson',
                'email': 'dan.thompson@email.com',
                'phone': '555-777-8888',
                'message': 'Can you provide more details about the property taxes and HOA fees?'
            },
            {
                'name': 'Eva Rodriguez',
                'email': 'eva.rodriguez@email.com',
                'phone': '555-999-0000',
                'message': 'I love this house! When is the earliest we could close?'
            }
        ]
        
        listings = list(Listing.objects.all())
        
        for contact_data in sample_contacts:
            if listings:  # Make sure we have listings
                selected_listing = random.choice(listings)
                Contact.objects.create(
                    listing=selected_listing.title,
                    listing_id=selected_listing.id,
                    name=contact_data['name'],
                    email=contact_data['email'],
                    phone=contact_data['phone'],
                    message=contact_data['message'],
                    contact_date=timezone.now() - timedelta(days=random.randint(1, 30)),
                    user_id=random.randint(1, 10)  # Assuming you have some users
                )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully seeded database with:\n'
                f'- {len(realtors)} realtors\n'
                f'- {Listing.objects.count()} listings\n'
                f'- {Contact.objects.count()} contacts'
            )
        )