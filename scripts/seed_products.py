import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import app, db, Product, Category

DEFAULT_CATEGORIES = [
    {"name": "Electrical", "description": "Electrical components"},
    {"name": "Mechanical", "description": "Mechanical parts"},
    {"name": "Consumables", "description": "Consumable items"},
]

DEFAULT_PRODUCTS = [
    {"name": "Fuse 10A", "description": "10A fuse", "quantity": 25, "price": 15.0, "category": "Electrical", "low_stock_threshold": 5},
    {"name": "Relay 12V", "description": "12V relay", "quantity": 12, "price": 120.0, "category": "Electrical", "low_stock_threshold": 3},
    {"name": "Bearing 6203", "description": "6203 bearing", "quantity": 40, "price": 75.0, "category": "Mechanical", "low_stock_threshold": 10},
    {"name": "Grease Tube", "description": "Multi-purpose grease", "quantity": 15, "price": 95.5, "category": "Consumables", "low_stock_threshold": 4},
]

def main():
    created_cats = 0
    created_prods = 0
    with app.app_context():
        # Ensure categories exist
        name_to_id = {}
        for c in DEFAULT_CATEGORIES:
            cat = Category.query.filter_by(name=c["name"]).first()
            if not cat:
                cat = Category(name=c["name"], description=c.get("description"))
                db.session.add(cat)
                db.session.flush()
                created_cats += 1
            name_to_id[c["name"]] = cat.id
        db.session.commit()

        # Seed products if none
        if Product.query.count() == 0:
            for p in DEFAULT_PRODUCTS:
                prod = Product(
                    name=p["name"],
                    description=p.get("description"),
                    quantity=p["quantity"],
                    price=p["price"],
                    category_id=name_to_id[p["category"]],
                    low_stock_threshold=p["low_stock_threshold"],
                )
                db.session.add(prod)
                created_prods += 1
            db.session.commit()

    print(f"Seeded categories: {created_cats}, products: {created_prods}")

if __name__ == '__main__':
    main()
