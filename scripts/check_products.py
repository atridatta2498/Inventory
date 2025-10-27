import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import app, db, Product, Category


def main():
    with app.app_context():
        prod_count = Product.query.count()
        cat_count = Category.query.count()
        print(f"Categories: {cat_count}")
        print(f"Products: {prod_count}")
        if prod_count:
            for p in Product.query.limit(10).all():
                print(f"- {p.id}: {p.name} (cat_id={p.category_id}) qty={p.quantity} price={p.price}")

if __name__ == '__main__':
    main()
