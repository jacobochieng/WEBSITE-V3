import os

# Create the main folder
main_folder = 'offline-website'
os.makedirs(main_folder, exist_ok=True)

# Create package.json
with open(os.path.join(main_folder, 'package.json'), 'w') as f:
    f.write('''{
  "name": "offline-website",
  "version": "1.0.0",
  "description": "Futuristic OFFLINE brand website",
  "main": "server.js",
  "scripts": {
    "start": "node server.js"
  },
  "dependencies": {
    "express": "^4.18.2",
    "body-parser": "^1.20.2",
    "mongoose": "^8.5.2",
    "axios": "^1.7.2"
  }
}
''')

# Create server.js
with open(os.path.join(main_folder, 'server.js'), 'w') as f:
    f.write('''const express = require('express');
const bodyParser = require('body-parser');
const axios = require('axios');
const fs = require('fs');
const path = require('path');
const app = express();
const port = 3000;

app.use(bodyParser.json());
app.use(express.static(path.join(__dirname, 'public')));

const usersFile = path.join(__dirname, 'db/users.json');
let users = [];
if (fs.existsSync(usersFile)) {
  users = JSON.parse(fs.readFileSync(usersFile));
}

app.post('/subscribe', (req, res) => {
  const { email, tier, paymentMethod } = req.body;
  users.push({ email, tier, paymentMethod, date: new Date() });
  fs.writeFileSync(usersFile, JSON.stringify(users));
  
  if (paymentMethod === 'mpesa') {
    res.json({ status: 'M-Pesa payment initiated. Check phone.' });
  } else if (paymentMethod === 'paypal') {
    res.json({ status: 'PayPal payment processed.' });
  }
});

app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'public/index.html'));
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
''')

# Create db folder and users.json
db_folder = os.path.join(main_folder, 'db')
os.makedirs(db_folder, exist_ok=True)
with open(os.path.join(db_folder, 'users.json'), 'w') as f:
    f.write('[]\n')

# Create public folder
public_folder = os.path.join(main_folder, 'public')
os.makedirs(public_folder, exist_ok=True)

# Create index.html
with open(os.path.join(public_folder, 'index.html'), 'w') as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OFFLINE - Futuristic Kenyan Brand</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <div class="glass-container">
    <header>
      <img src="images/logo.png" alt="OFFLINE Logo" class="logo">
      <h1>OFFLINE</h1>
      <p>Futuristic Vibes Developed in Kenya</p>
    </header>
    <nav>
      <ul>
        <li><a href="https://instagram.com/offlinekenya" target="_blank">Instagram</a></li>
        <li><a href="https://x.com/offlinekenya" target="_blank">X (Twitter)</a></li>
        <li><a href="https://youtube.com/offlinekenya" target="_blank">YouTube Videos</a></li>
        <li><a href="https://spotify.com/offlinekenya" target="_blank">Spotify Music</a></li>
        <li><a href="#shop">Shop Merch</a></li>
        <li><a href="subscription.html">Subscribe for Exclusives</a></li>
        <li><a href="#contact">Contact Us</a></li>
      </ul>
    </nav>
    <section id="shop">
      <h2>Shop Futuristic Merch</h2>
      <p>Denim, bags, and innovative Kenyan-inspired fashion.</p>
    </section>
    <section id="contact">
      <h2>Contact</h2>
      <form id="contact-form">
        <input type="email" placeholder="Your Email" required>
        <button type="submit">Send</button>
      </form>
    </section>
  </div>
  <script src="js/script.js"></script>
</body>
</html>
''')

# Create subscription.html
with open(os.path.join(public_folder, 'subscription.html'), 'w') as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Subscribe to OFFLINE</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <div class="glass-container">
    <h1>Subscribe Now</h1>
    <p>Unlock exclusive content and merch discounts.</p>
    <form id="subscription-form">
      <label>Email: <input type="email" name="email" required></label>
      <label>Tier:
        <select name="tier">
          <option value="premium">Premium (500 KSH/month)</option>
          <option value="vip">VIP (1000 KSH/month)</option>
        </select>
      </label>
      <label>Payment:
        <select name="paymentMethod">
          <option value="mpesa">M-Pesa (Primary)</option>
          <option value="paypal">PayPal (Secondary)</option>
        </select>
      </label>
      <button type="submit">Subscribe</button>
      <div id="paypal-button-container"></div>
    </form>
  </div>
  <script src="https://www.paypal.com/sdk/js?client-id=YOUR_PAYPAL_CLIENT_ID&currency=USD"></script>
  <script src="js/payment.js"></script>
  <script src="js/script.js"></script>
</body>
</html>
''')

# Create css folder and style.css
css_folder = os.path.join(public_folder, 'css')
os.makedirs(css_folder, exist_ok=True)
with open(os.path.join(css_folder, 'style.css'), 'w') as f:
    f.write('''body {
  background: url('../images/background.jpg') no-repeat center/cover;
  font-family: 'Arial', sans-serif;
  color: #fff;
  margin: 0;
  padding: 0;
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
}

.glass-container {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 20px;
  padding: 40px;
  max-width: 800px;
  text-align: center;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.37);
}

.logo { width: 150px; }

h1 { font-size: 3em; color: #00ffcc; }

ul { list-style: none; padding: 0; }

li a {
  display: block;
  margin: 10px 0;
  padding: 15px;
  background: rgba(0, 0, 0, 0.5);
  border-radius: 10px;
  text-decoration: none;
  color: #fff;
  transition: transform 0.3s;
}

li a:hover { transform: scale(1.05); }

form { margin-top: 20px; }

input, select, button {
  display: block;
  margin: 10px auto;
  padding: 10px;
  width: 80%;
  border-radius: 5px;
  border: none;
}

button { background: #00ffcc; color: #000; cursor: pointer; }

@media (max-width: 600px) {
  .glass-container { padding: 20px; }
  h1 { font-size: 2em; }
}
''')

# Create js folder and scripts
js_folder = os.path.join(public_folder, 'js')
os.makedirs(js_folder, exist_ok=True)

with open(os.path.join(js_folder, 'script.js'), 'w') as f:
    f.write('''document.addEventListener('DOMContentLoaded', () => {
  const contactForm = document.getElementById('contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      alert('Message sent!');
    });
  }

  const subForm = document.getElementById('subscription-form');
  if (subForm) {
    subForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const formData = new FormData(subForm);
      const data = Object.fromEntries(formData);
      const response = await fetch('/subscribe', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });
      const result = await response.json();
      alert(result.status);
    });
  }
});
''')

with open(os.path.join(js_folder, 'payment.js'), 'w') as f:
    f.write('''// PayPal Button (client-side)
paypal.Buttons({
  createOrder: function(data, actions) {
    return actions.order.create({
      purchase_units: [{
        amount: { value: '10.00' }
      }]
    });
  },
  onApprove: function(data, actions) {
    return actions.order.capture().then(function(details) {
      alert('Payment successful!');
    });
  }
}).render('#paypal-button-container');
''')

# Create images folder (placeholders - you'll need to add actual images)
images_folder = os.path.join(public_folder, 'images')
os.makedirs(images_folder, exist_ok=True)
# Note: Add logo.png and background.jpg manually or download placeholders

# Create README.md
with open(os.path.join(main_folder, 'README.md'), 'w') as f:
    f.write('''# OFFLINE Website

## Setup
1. Install Node.js.
2. Run `npm install`.
3. Run `node server.js`.
4. Open http://localhost:3000 in browser.

## API Keys
- M-Pesa: Register at https://developer.safaricom.co.ke/ and add keys to server.js.
- PayPal: Get client ID from https://developer.paypal.com/ and add to subscription.html.
- Deploy: Use Vercel for free global hosting.

## Customization
Add real links/images. For production, use MongoDB.
''')

print("Folder 'offline-website' created successfully with all files!")