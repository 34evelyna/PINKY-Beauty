PINKY BEAUTY — COMPLETE LEARNING PROJECT

1) Make a backup of your current PINKY folder.
2) Install Flask in VS Code terminal:
   python -m pip install flask
3) Copy app.py and the templates/static folders into your PINKY project.
4) Keep your own images in static/images with these exact names:
   face-cream.jpg, lip-gloss.jpg, body-lotion.jpg, beauty-banner.jpg
   (If you don't have beauty-banner.jpg, the hero section will have no image.)
5) Run:
   python app.py
6) Open:
   http://127.0.0.1:5000

Features included:
- Homepage and product cards
- Search and category filters
- Cart with quantity increment/decrement, remove, clear and total
- Checkout order summary
- Customer name, phone and address form
- Order record saved to SQLite (pinky.db)
- Order confirmation
- Product reviews saved to SQLite
- Admin login and order dashboard

LIMITATIONS / IMPORTANT:
- This is a learning/demo project, not production-ready.
- The payment choice does NOT collect Mobile Money or card payments.
- The order total is passed from the browser and must be recalculated/validated on the server before a real launch.
- Admin demo password is "change-me"; use a private environment variable PINKY_ADMIN_PASSWORD and a strong secret key before deployment.
- For a real online shop, use secure hosting, server-side validation, CSRF protection, secure admin authentication, and an authorized payment provider. Get a trusted adult's help with real payments/business setup.
