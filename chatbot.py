import random

responses = {
    "hello": [
        "Hello! Welcome to our Customer Support.",
        "Hi! How can I help you today?",
        "Hello! What can I do for you?"
    ],

    "hi": [
        "Hi! Nice to meet you.",
        "Hello! How may I assist you?"
    ],

    "hey": [
        "Hey! How can I help you?"
    ],

    "price": [
        "Our products start from ₹499.",
        "Prices vary depending on the product."
    ],

    "delivery": [
        "Delivery takes 3-5 business days.",
        "Your order will arrive within one week."
    ],

    "refund": [
        "Refunds are processed within 7 working days.",
        "You can request a refund from the Orders section."
    ],

    "return": [
        "Returns are accepted within 7 days after delivery."
    ],

    "payment": [
        "We accept UPI, Credit Card, Debit Card and Net Banking."
    ],

    "order": [
        "Please share your Order ID to track your order."
    ],

    "track": [
        "Please enter your Order ID for tracking."
    ],

    "cancel": [
        "You can cancel your order before it is shipped."
    ],

    "contact": [
        "Email: support@company.com\nPhone: +91-9876543210"
    ],

    "email": [
        "Our support email is support@company.com"
    ],

    "phone": [
        "Call us at +91-9876543210"
    ],

    "hours": [
        "Customer Support is available from 9:00 AM to 6:00 PM."
    ],

    "thanks": [
        "You're welcome 😊",
        "Happy to help!"
    ],

    "thank you": [
        "You're welcome 😊"
    ],

    "bye": [
        "Goodbye! Have a wonderful day.",
        "Thank you for contacting us."
    ],
    "ok": [
        "Okay! Let me know if you have any other questions."
    ]
}


def get_response(user_input):
    user_input = user_input.lower().strip()

    for keyword in responses:
        if keyword in user_input:
            return random.choice(responses[keyword])

    return ("Sorry, I couldn't understand your question.\n"
            "You can ask about:\n"
            "• Price\n"
            "• Delivery\n"
            "• Refund\n"
            "• Payment\n"
            "• Order Tracking\n"
            "• Contact Information")