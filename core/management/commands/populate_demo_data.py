from django.core.management.base import BaseCommand
from core.models import Company, CustomUser
from products.models import Product
from orders.models import Order
from rest_framework.authtoken.models import Token

class Command(BaseCommand):
    help = 'Populate demo data for testing'
    
    def handle(self, *args, **options):
        self.stdout.write('Clearing existing data...')
        Order.objects.all().delete()
        Product.objects.all().delete()
        CustomUser.objects.all().delete()
        Company.objects.all().delete()
        Token.objects.all().delete()
        
        self.stdout.write('Creating companies...')
        company1 = Company.objects.create(name="TechCorp")
        company2 = Company.objects.create(name="RetailCo")
        
        self.stdout.write('Creating users for TechCorp...')
        admin1 = CustomUser.objects.create_user(
            username="admin1", 
            email="admin1@techcorp.com",
            password="pass123", 
            company=company1, 
            role="admin",
        )
        admin1.is_staff = True
        admin1.is_superuser = True
        admin1.save()
        Token.objects.create(user=admin1)
        
        operator1 = CustomUser.objects.create_user(
            username="operator1", 
            email="op1@techcorp.com",
            password="pass123", 
            company=company1, 
            role="operator"
        )
        Token.objects.create(user=operator1)
        
        viewer1 = CustomUser.objects.create_user(
            username="viewer1", 
            email="viewer1@techcorp.com",
            password="pass123", 
            company=company1, 
            role="viewer"
        )
        Token.objects.create(user=viewer1)
        
        self.stdout.write('Creating users for RetailCo...')
        admin2 = CustomUser.objects.create_user(
            username="admin2", 
            email="admin2@retailco.com",
            password="pass123", 
            company=company2, 
            role="admin"
        )
        admin2.is_staff = True
        admin2.save()
        Token.objects.create(user=admin2)
        
        self.stdout.write('Creating products...')
        p1 = Product.objects.create(
            company=company1, 
            name="Laptop", 
            price=999.99,
            stock=50, 
            created_by=admin1
        )
        
        Product.objects.create(
            company=company1, 
            name="Mouse", 
            price=29.99,
            stock=200, 
            created_by=admin1
        )
        
        Product.objects.create(
            company=company2, 
            name="Desk Chair", 
            price=299.99,
            stock=30, 
            created_by=admin2
        )
        
        self.stdout.write('Creating sample orders...')
        Order.objects.create(
            company=company1,
            product=p1,
            quantity=2,
            created_by=admin1,
            status='success'
        )
        p1.stock -= 2
        p1.save()

        Order.objects.create(
            company=company1,
            product=p1,
            quantity=1,
            created_by=operator1,
            status='pending'
        )
        
        self.stdout.write(self.style.SUCCESS('\n=== Demo Data Created Successfully! ==='))
        self.stdout.write(self.style.SUCCESS('\nDemo Users:'))
        self.stdout.write('  TechCorp Admin:    admin1 / pass123')
        self.stdout.write('  TechCorp Operator: operator1 / pass123')
        self.stdout.write('  TechCorp Viewer:   viewer1 / pass123')
        self.stdout.write('  RetailCo Admin:    admin2 / pass123')
