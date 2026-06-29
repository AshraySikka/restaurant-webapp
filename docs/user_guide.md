# Urban Spark: Complete User Guide

> **Welcome!** This guide explains how to use every part of the Urban Spark restaurant web application. Whether you're a customer ordering food, a manager running reports, or a kitchen staff member preparing orders, this guide has step-by-step instructions just for you.

---

## Table of Contents

1. [Getting Started — The Homepage](#1-getting-started--the-homepage)
2. [Browsing the Menu (No Login Required)](#2-browsing-the-menu-no-login-required)
3. [Booking a Table (No Login Required)](#3-booking-a-table-no-login-required)
4. [Customer Accounts](#4-customer-accounts)
   - [Creating a Customer Account (Sign Up)](#41-creating-a-customer-account-sign-up)
   - [Logging In as a Customer](#42-logging-in-as-a-customer)
   - [Customer Dashboard](#43-customer-dashboard)
   - [Placing an Order](#44-placing-an-order)
   - [Checkout, Taxes & Loyalty Points](#45-checkout-taxes--loyalty-points)
   - [Viewing Your Orders](#46-viewing-your-orders)
   - [Viewing Your Reservations & Pre-Orders](#47-viewing-your-reservations--pre-orders)
   - [Editing Your Profile](#48-editing-your-profile)
5. [Staff Login](#5-staff-login)
6. [Manager Role](#6-manager-role)
   - [Manager Dashboard & Notes](#61-manager-dashboard--notes)
   - [Managing Staff & Shifts](#62-managing-staff--shifts)
   - [Staff Invites](#63-staff-invites)
   - [Managing Customers](#64-managing-customers)
   - [Managing Orders (Manager View)](#65-managing-orders-manager-view)
   - [Managing Reservations (Manager View)](#66-managing-reservations-manager-view)
   - [Menu Items (Staff Preview)](#67-menu-items-staff-preview)
   - [Categories](#68-categories)
   - [Tags](#69-tags)
   - [Reports & Inventory Overview](#610-reports--inventory-overview)
   - [Inventory Management](#611-inventory-management)
   - [Restaurant Details](#612-restaurant-details)
   - [Table Management](#613-table-management)
7. [Owner Role](#7-owner-role)
8. [Server / Host Role (staff1)](#8-server--host-role)
9. [Kitchen Staff Role (kitchen1)](#9-kitchen-staff-role-kitchen1)
10. [Delivery Driver Role (driver1)](#10-delivery-driver-role-driver1)
11. [Staff Sign Up Process](#11-staff-sign-up-process)
12. [Quick Reference — Login URLs](#12-quick-reference--login-urls)

---

## 1. Getting Started — The Homepage

**URL:** `http://127.0.0.1:8000/`

When you first open Urban Spark in your web browser, you will see the **Home Page**.

![Homepage](screenshots/homepage_public.png)

### What You See:
- **Top navigation bar** with links: HOME, MENU, BOOK A TABLE, PLACE AN ORDER, LOGIN, STAFF VIEW
- A welcome message: *"Welcome to Urban Spark! Discover, explore, and taste our delicious recipes."*
- Two big buttons in the **Get Started** section:
  - **PLACE AN ORDER** — Takes you directly to the menu to order food
  - **BOOK A TABLE** — Takes you to reserve a table at the restaurant

### What To Do:
- If you just want to **look at the menu**, click **MENU** in the top bar
- If you want to **order food**, click **PLACE AN ORDER**
- If you want to **reserve a table**, click **BOOK A TABLE**
- If you have an account, click **LOGIN** to sign in

---

## 2. Browsing the Menu (No Login Required)

**URL:** `http://127.0.0.1:8000/menu-item/`

You do **not** need to create an account to browse the menu. Simply click **MENU** in the top navigation bar.

![Menu Page](screenshots/menu_page_top.png)

### What You See:
- **Left sidebar — Categories:** Click any category to jump to it:
  - All, Pizza, Salads, Sandwiches, Pasta, Seafood, Mains, Burgers, Desserts, Drinks
- **Main area — Menu Items:** Each item shows:
  - A photo (or placeholder)
  - Name and description
  - Price
  - **Dietary/Popular Tags** (e.g., Vegan, Vegetarian, Popular)
  - **"+ ADD TO CART"** button
- **Right sidebar — Your Cart:** Shows items you've added

![Menu Bottom](screenshots/menu_page_bottom.png)

> **Tip:** Click a category name on the left to scroll directly to that section.

---

## 3. Booking a Table (No Login Required)

**URL:** `http://127.0.0.1:8000/reservation/new/`

You can book a table without logging in. Click **BOOK A TABLE** in the top navigation. The booking system uses an interactive floor plan so you can pick exactly where you want to sit.

![Book a Table Form](screenshots/book_a_table_form.png)

### How to Book a Table:

**Step 1:** Select a **Restaurant** from the dropdown.

**Step 2:** Pick a **Date and Time** and select a **Duration** (30 mins up to 2 hours).

**Step 3:** Enter your **Party Size**. 
> *Note: If your party is larger than 20, the system will prompt you to call the restaurant directly to arrange a special booking.*

**Step 4:** Select your table(s) from the **Interactive Floor Plan** that appears on the right. 
- **Green tables** are available.
- **Greyed-out tables** are either already booked during your selected time/duration or cannot fit your party size.
- **Large Parties (9-20 people):** You will be instructed to click multiple tables until you have selected enough combined seats for your party!

![Interactive Floor Plan](screenshots/interactive_floor_plan.png)

**Step 5:** Fill in your Contact Information (Guest Name, Email, Phone). *If logged in, this pre-fills automatically.*

**Step 6:** Click **Confirm and Pay Deposit**. You will be redirected to a secure Stripe payment page to pay the $10.00 reservation deposit.

![Deposit Payment Page](screenshots/deposit_payment_page.png)

---

## 4. Customer Accounts

### 4.1 Creating a Customer Account (Sign Up)

**URL:** `http://127.0.0.1:8000/restaurant/customer_signup/`

If you don't have an account yet, click **LOGIN** in the top bar, then click the **Sign Up** link.

![Customer Sign Up](screenshots/customer_signup.png)

### How to Sign Up:

**Step 1:** Fill in your **First Name** and **Last Name**

**Step 2:** Choose a **Username** (letters, numbers, and @/./+/-/_ only, max 150 characters)

**Step 3:** Enter your **Email** address

**Step 4:** Create a **Password** (must be at least 8 characters, not too simple)

**Step 5:** Click **Sign Up**

---

### 4.2 Logging In as a Customer

**URL:** `http://127.0.0.1:8000/restaurant/customer_login/`

Click **LOGIN** in the top navigation bar.

![Customer Login](screenshots/customer_login.png)

### How to Log In:

**Step 1:** Type your **Username** and **Password**

**Step 2:** Click the **LOGIN** button

**Step 3:** You will be taken to your **Dashboard** and see "Login Successful!"

---

### 4.3 Customer Dashboard

**URL:** `http://127.0.0.1:8000/customer/dashboard/`

After logging in, you arrive at your personal dashboard.

![Customer Dashboard](screenshots/customer_dashboard.png)

### What You See:
- **Your name** and member-since date in the left sidebar
- **Left sidebar links:** Place an Order, Book a Table, Order History, My Reservations, Edit Profile
- **Loyalty Points box** — You earn **10 points for every $1 spent**. Redeem **1000 pts for $10 off**.
- **Upcoming Reservations** — Your confirmed table bookings
- **Recent Orders** — Your last few orders with status and totals

---

### 4.4 Placing an Order

**URL:** `http://127.0.0.1:8000/menu-item/`

Click **PLACE AN ORDER** in the top navigation. Browse the menu, select items using **"+ ADD TO CART"**, and adjust quantities in the right sidebar. When ready, click **PROCEED TO CHECKOUT**.

---

### 4.5 Checkout, Taxes & Loyalty Points

**URL:** `http://127.0.0.1:8000/order/new/`

![Review Your Order Checkout](screenshots/review_your_order_checkout.png)

### How to Complete Your Order:

**Step 1:** Choose your **Order Type** (Dine In, Take Out, or Delivery).

**Step 2:** Choose whether to **use Loyalty Points** from the dropdown.

**Step 3:** Review your **Order Summary**. This page shows your itemized cart, the calculated subtotal, a 5% tax rate application, and the final total.

**Step 4:** Click **CONFIRM ORDER**.

**Step 5:** You will be redirected to the secure **Payment Page** to enter your card details and finalize the transaction.

![Order Payment Page](screenshots/order_payment_page.png)

---

### 4.6 Viewing Your Orders

**URL:** `http://127.0.0.1:8000/order/`

Click **MY ORDERS** in the top navigation bar.

![My Orders Page](screenshots/my_orders_page.png)

Clicking **View** on any order shows you:
- Order Type, Status, Payment Status, Items, and Totals.
- A **PAY NOW** button will appear here if you bypassed payment and still owe a balance.

---

### 4.7 Viewing Your Reservations & Pre-Orders

**URL:** `http://127.0.0.1:8000/reservation/`

Click **MY RESERVATIONS** in the top navigation bar.

![My Reservations Page](screenshots/my_reservations_page.png)

### What You See:
- A table showing all your reservations.
- **Deposit Pending Banners:** If you haven't paid your $10 deposit, a banner will prompt you to complete payment to secure your table.
- **Pre-Orders:** When viewing a confirmed reservation, you have the option to attach a **Pre-Order**. This allows you to order food in advance so the kitchen can prepare it as soon as you sit down!

---

### 4.8 Editing Your Profile

**URL:** `http://127.0.0.1:8000/restaurant/customer/{your-id}/edit/`

From your dashboard, click **MY ACCOUNT**, then **Edit Profile**. Here you can update your phone number, address, name, email, or change your password.

---

## 5. Staff Login

**URL:** `http://127.0.0.1:8000/restaurant/staff_login/`

Staff members use a **different login page** from customers.

![Staff Login Page](screenshots/staff_login_page.png)

Go to the URL above or click **STAFF VIEW**. Enter your Username and Password. You will be taken to the specific dashboard that matches your role.

---

## 6. Manager Role

**Login:** username `manager1`, password `TestPass123!`

### 6.1 Manager Dashboard & Notes

**URL:** `http://127.0.0.1:8000/restaurant/manager/`

![Manager Dashboard](screenshots/manager_dashboard.png)

The Manager Dashboard is your control centre. In addition to managing sections (Staff, Customers, Orders, Inventory, etc.), you have access to **Manager Notes**.

**Manager Notes:**
You can broadcast important messages (e.g., "Kitchen closing 30 mins early") to specific roles (like Kitchen Staff) or all staff. These notes appear instantly at the top of their respective dashboards and expire automatically after 24 hours.

![Manager Notes](screenshots/manager_notes_dashboard.png)

---

### 6.2 Managing Staff & Shifts

**URL:** `http://127.0.0.1:8000/staff/`

Click **STAFF** on the Manager Dashboard.

![Staff Management](screenshots/staff_management_page.png)

The Staff list now displays the **Role** and **Shift Times** (Start/End) for every employee, allowing you to easily see who is scheduled to work and when.

---

### 6.3 Staff Invites

**URL:** `http://127.0.0.1:8000/staff-invites/`

Click **STAFF INVITES** to send secure registration links to new employees based on their email and designated role.

---

### 6.4 Managing Customers
View all registered customers, their contact info, and their loyalty point balances.

### 6.5 Managing Orders (Manager View)
View, edit, or cancel any order across the restaurant. Monitor statuses (Pending → Preparing → Ready → Out for Delivery → Delivered).

### 6.6 Managing Reservations (Manager View)
View all upcoming reservations, party sizes, duration, and deposit statuses.

### 6.7 Menu Items (Staff Preview)
A read-only preview of the menu as the customer sees it.

### 6.8 Categories & 6.9 Tags
Manage menu grouping (Pizza, Salads, etc.) and visual tags (Vegan, Popular, Contains Nuts).

### 6.10 Reports & Inventory Overview
View Menu Item Popularity Rankings (filtered by date) and a quick overview of any depleted inventory.

### 6.11 Inventory Management
Update stock levels. If an item drops below its "Reorder Level", a yellow **LOW STOCK** banner alerts management instantly.

### 6.12 Restaurant Details
Edit opening hours or temporarily Deactivate the restaurant to pause incoming reservations/orders.

### 6.13 Table Management
View and edit the physical tables available in the restaurant.

---

## 7. Owner Role

**Login:** username `owner1`, password `TestPass123!`
**URL:** `http://127.0.0.1:8000/restaurant/owner/`

The Owner has the highest level of access. They possess all Manager privileges, plus the ability to manage global **Restaurant Locations** (creating new franchise locations, setting global coordinates, etc.).

---

## 8. Server / Host Role

**Login:** username `server1` (Assigned tables) or `server2`
**URL:** `http://127.0.0.1:8000/restaurant/server/`

The Server/Host dashboard is the most dynamic interface, built specifically for front-of-house operations.

![Server Host Dashboard](screenshots/server_host_dashboard.png)

### Key Features:

**1. Live Floor Plan & List Views:**
Toggle between a standard list of tables or the **Visual Floor Plan**, which shows a real-time, colour-coded map of the dining room (Green = Available, Orange = Occupied, Blue = Reserved, Yellow = Needs Cleaning).

![Server Floor Plan](screenshots/server_floor_plan.png)

**2. Notifications Bar:**
A live feed at the top of the dashboard alerts servers to:
- **Order Ready:** The kitchen has finished food for one of your tables.
- **Table Attention:** A host has flagged that your table needs assistance.
- **Transfer Requests:** Another server wants to transfer a table to you.

![Server Notifications](screenshots/server_notifications.png)

**3. Activating Pre-Orders:**
If a reserved table attached a Pre-Order, an **"Activate Pre-Order"** button appears when you view the table. Clicking this instantly sends the pre-ordered items to the kitchen!

![Activate Pre-Order](screenshots/activate_preorder.png)

**4. Table Transfers:**
Servers can request to transfer an occupied table to another server (e.g., d◊uring a shift change). The receiving server gets a notification to Accept or Reject the transfer.

![Table Transfer Request](screenshots/table_transfer_request.png)

---

## 9. Kitchen Staff Role (kitchen1)

**Login:** username `kitchen1`, password `TestPass123!`
**URL:** `http://127.0.0.1:8000/restaurant/kitchen/`

![Kitchen Dashboard](screenshots/kitchen_dashboard.png)

The Kitchen Dashboard shows all active orders that need preparation.
- Read **Manager Notes** broadcasted specifically to the kitchen.
- View special instructions (e.g., Allergies highlighted in red).
- Update statuses: **PENDING → PREPARING → READY**. (Marking an item "Ready" pings the Server or Driver).

---

## 10. Delivery Driver Role (driver1)

**Login:** username `driver1`, password `TestPass123!`
**URL:** `http://127.0.0.1:8000/restaurant/driver/`

![Driver Dashboard](screenshots/driver_dashboard.png)

The Driver Dashboard shows all delivery orders assigned to this driver.
- The system uses **Auto-Assignment** (Round-Robin) to fairly distribute incoming deliveries to active drivers.
- View the delivery address, order #, and customer.
- Click **MARK AS DELIVERED** once the food is dropped off.

---

## 11. Staff Sign Up Process

New staff members cannot sign up on their own — they need to be **invited by a Manager or Owner**.

**Step 1:** Manager creates an invite under "Staff Invites".
**Step 2:** The manager shares the sign-up link: `http://127.0.0.1:8000/restaurant/staff_signup/`
**Step 3:** The staff member fills in their details (Email must match the invite).
**Step 4:** Click **SIGN UP** and log in.

![Staff Sign Up](screenshots/staff_signup_page.png)

---

## 12. Quick Reference — Login URLs

| Who You Are | Login URL | After Login |
|-------------|-----------|-------------|
| Customer | `/restaurant/customer_login/` | Customer Dashboard |
| Manager | `/restaurant/staff_login/` | Manager Dashboard |
| Owner | `/restaurant/staff_login/` | Owner Dashboard |
| Kitchen Staff | `/restaurant/staff_login/` | Kitchen Dashboard |
| Delivery Driver | `/restaurant/staff_login/` | Driver Dashboard |
| Server/Host | `/restaurant/staff_login/` | Server/Host Dashboard |

### Common Customer URLs:
| Page | URL |
|------|-----|
| Home | `/` |
| Menu | `/menu-item/` |
| Book a Table | `/reservation/new/` |
| My Dashboard | `/customer/dashboard/` |
| My Orders | `/order/` |
| My Reservations | `/reservation/` |

---

*Urban Spark User Guide — Last updated May 2026*
*For technical support, contact your system administrator.*