"""
generate_fake_documents.py
--------------------------
Generates a large synthetic enterprise knowledge base for the AI Customer Support Agent.

Purpose:
    Creates 10 realistic company support documents (as .txt files) that simulate
    an enterprise knowledge base. Each document contains 2000-4000 words with
    headings, sections, structured policies, and step-by-step instructions.

Architecture Role:
    This script is run once during project setup to populate the data/documents/
    directory. These documents are then ingested, chunked, embedded, and indexed
    into the vector store by the ingestion pipeline.

Documents generated:
    1.  refund_policy.txt
    2.  shipping_policy.txt
    3.  warranty_policy.txt
    4.  product_manual_smartphone.txt
    5.  product_manual_laptop.txt
    6.  troubleshooting_guide.txt
    7.  account_management_guide.txt
    8.  faq_support_guide.txt
    9.  enterprise_support_policy.txt
    10. subscription_billing_policy.txt
"""

import os
import sys

# ---------------------------------------------------------------------------
# Document content definitions
# ---------------------------------------------------------------------------

DOCUMENTS = {
    # -----------------------------------------------------------------------
    # 1. REFUND POLICY
    # -----------------------------------------------------------------------
    "refund_policy.txt": """
TECHCORP GLOBAL — REFUND POLICY
================================
Document Version: 4.2 | Effective Date: January 1, 2026 | Department: Customer Service

TABLE OF CONTENTS
-----------------
1. Overview
2. Eligibility for Refunds
3. Non-Refundable Items
4. Refund Request Process
5. Refund Processing Times
6. Refund Methods
7. Partial Refunds
8. Damaged or Defective Products
9. Refund for Digital Products
10. International Refund Policy
11. Escalation Process
12. Contact Information

1. OVERVIEW
-----------
TechCorp Global is committed to providing the highest quality products and services to our customers. We understand that sometimes a purchase may not meet expectations. This Refund Policy outlines the terms and conditions under which refunds may be issued. Our goal is to ensure fair and transparent processing of all refund requests while maintaining the trust our customers place in us.

This policy applies to all products purchased directly from TechCorp Global through our official website (www.techcorp-global.com), authorized retail partners, and enterprise procurement channels. Products purchased through unauthorized third-party sellers may not be eligible for refunds under this policy.

All refund requests are subject to review by our Customer Service team. TechCorp Global reserves the right to deny refund requests that do not comply with the terms stated in this policy.

2. ELIGIBILITY FOR REFUNDS
---------------------------
To be eligible for a refund, the following conditions must be met:

a) TIME WINDOW: The refund request must be submitted within 30 calendar days from the date of purchase for physical products, and within 14 calendar days for digital products and software licenses.

b) PRODUCT CONDITION: Physical products must be returned in their original packaging, unused and in resalable condition. All accessories, manuals, and promotional items included with the purchase must be returned. Products showing signs of physical damage caused by the customer, water damage, or unauthorized modifications are not eligible for refund.

c) PROOF OF PURCHASE: A valid receipt, order confirmation email, or order number must be provided. Purchases made with gift cards require the original gift card number and transaction reference.

d) REGISTRATION STATUS: Products that have been registered under a customer's account and have had warranties activated may be subject to a restocking fee of 15% of the original purchase price.

e) BUNDLE PURCHASES: If a product was purchased as part of a bundle or promotional package, the entire bundle must be returned for a full refund. Individual items from a bundle may be returned for a partial refund based on the standalone price of the item.

f) ENTERPRISE PURCHASES: Orders placed through enterprise procurement channels are subject to the terms outlined in the enterprise agreement. Standard refund timelines may be extended to 60 calendar days for enterprise customers.

3. NON-REFUNDABLE ITEMS
------------------------
The following items are not eligible for refunds:

- Customized or personalized products (engraved devices, custom-built configurations)
- Software licenses that have been activated or redeemed
- Subscription services after the first billing cycle (see Subscription Billing Policy)
- Gift cards and promotional credits
- Products purchased during final clearance sales (marked as "Final Sale")
- Consumable products that have been opened (screen protectors, cables, earbuds)
- Training and certification services that have been partially or fully delivered
- Installation and setup services that have been completed
- Extended warranty plans after 30 days from purchase

4. REFUND REQUEST PROCESS
--------------------------
Step 1: Log in to your TechCorp Global account at www.techcorp-global.com/account.
Step 2: Navigate to "Order History" and select the order containing the item(s) you wish to return.
Step 3: Click "Request Refund" and select the item(s) and reason for return.
Step 4: Choose your preferred return shipping method (prepaid label or self-ship).
Step 5: Print the return shipping label and packing slip.
Step 6: Package the product securely in its original packaging.
Step 7: Drop off the package at any authorized shipping carrier location.
Step 8: Once the return is received and inspected, you will receive an email notification.
Step 9: The refund will be processed within 5-10 business days after inspection approval.

For customers who purchased in-store, refund requests can be initiated at any TechCorp Global retail location. Bring the product and proof of purchase to the customer service desk.

Phone support is available for refund requests at 1-800-TECH-CORP (1-800-832-4267), Monday through Friday, 8:00 AM to 8:00 PM EST, and Saturday 9:00 AM to 5:00 PM EST.

5. REFUND PROCESSING TIMES
----------------------------
Refund processing times vary based on the original payment method:

- Credit Card: 5-10 business days after approval
- Debit Card: 5-10 business days after approval
- PayPal: 3-5 business days after approval
- Bank Transfer: 7-14 business days after approval
- Store Credit: Immediately upon approval
- Gift Card: 3-5 business days (issued as new gift card)
- Enterprise Invoice: Net 30 terms from approval date
- Cryptocurrency: 10-15 business days (converted at current market rate)

Please note that during peak seasons (November through January), processing times may be extended by an additional 3-5 business days due to high volume.

6. REFUND METHODS
------------------
Refunds are issued to the original payment method by default. Customers may request an alternative refund method in the following cases:

- Original payment method is no longer active: Refund issued as store credit or bank transfer
- Customer preference: Customer may opt for store credit (receives an additional 5% bonus credit)
- Enterprise accounts: Refunds applied as credit to the enterprise account balance

7. PARTIAL REFUNDS
--------------------
Partial refunds may be issued in the following scenarios:

a) The product is returned outside the standard return window but within 60 days (50% refund)
b) The product is returned with missing accessories (refund minus replacement cost of accessories)
c) The product shows minor signs of use but is otherwise in good condition (85% refund)
d) Individual items from a bundle are returned (prorated based on standalone pricing)
e) The product packaging is damaged or missing (90% refund)

8. DAMAGED OR DEFECTIVE PRODUCTS
----------------------------------
If you receive a damaged or defective product, please contact us within 48 hours of delivery. For damaged or defective products:

- Full refund is provided regardless of the standard return window
- TechCorp Global covers all return shipping costs
- A prepaid shipping label will be emailed within 24 hours
- Expedited replacement can be arranged at no additional cost
- Photos of the damage may be required for quality assurance purposes
- Products with manufacturing defects are also covered under our Warranty Policy

For products damaged during shipping, TechCorp Global will file a claim with the shipping carrier on your behalf. You may be asked to retain the original packaging for inspection.

9. REFUND FOR DIGITAL PRODUCTS
--------------------------------
Digital products including software, e-books, online courses, and digital subscriptions have specific refund terms:

- Software licenses: Refundable within 14 days if not activated
- E-books: Refundable within 7 days if less than 20% has been accessed
- Online courses: Refundable within 14 days if less than 25% of content has been consumed
- Digital subscriptions: First-month refund available within 7 days of initial purchase
- Cloud storage: Prorated refund for unused months on annual plans

10. INTERNATIONAL REFUND POLICY
---------------------------------
For international orders, the following additional terms apply:

- Return shipping costs are the responsibility of the customer unless the product is defective
- Customs duties and taxes paid at import are non-refundable by TechCorp Global
- International refunds are processed in the original transaction currency
- Currency conversion fees charged by the customer's bank are non-refundable
- International refund processing may take an additional 5-10 business days
- Customers in the European Union have additional rights under EU consumer protection laws, including a 14-day cooling-off period

11. ESCALATION PROCESS
------------------------
If you are unsatisfied with a refund decision:

Level 1: Contact Customer Service at 1-800-TECH-CORP or support@techcorp-global.com
Level 2: Request escalation to a Customer Service Supervisor (response within 24 hours)
Level 3: File a formal complaint with the Resolution Department at resolutions@techcorp-global.com
Level 4: Contact our Consumer Advocacy Office at advocacy@techcorp-global.com (response within 48 hours)

All escalation requests are reviewed within 5 business days. Decisions made at Level 4 are final.

12. CONTACT INFORMATION
-------------------------
Customer Service Phone: 1-800-TECH-CORP (1-800-832-4267)
Email: support@techcorp-global.com
Live Chat: Available on www.techcorp-global.com (24/7)
Mailing Address: TechCorp Global, Customer Service Department, 500 Innovation Drive, Suite 200, San Francisco, CA 94105

This policy is subject to change. The most current version is always available at www.techcorp-global.com/refund-policy.
""",

    # -----------------------------------------------------------------------
    # 2. SHIPPING POLICY
    # -----------------------------------------------------------------------
    "shipping_policy.txt": """
TECHCORP GLOBAL — SHIPPING POLICY
===================================
Document Version: 3.8 | Effective Date: January 1, 2026 | Department: Logistics

TABLE OF CONTENTS
-----------------
1. Overview
2. Domestic Shipping Options
3. International Shipping
4. Order Processing Times
5. Shipping Rates and Fees
6. Order Tracking
7. Delivery Attempts and Missed Deliveries
8. Shipping Restrictions
9. Address Requirements
10. Lost or Damaged Shipments
11. Expedited and Same-Day Delivery
12. Enterprise and Bulk Shipping
13. Holiday Shipping Schedule
14. Contact Information

1. OVERVIEW
-----------
TechCorp Global is dedicated to providing reliable and efficient shipping services for all orders. We partner with leading shipping carriers including FedEx, UPS, USPS, and DHL to ensure timely delivery of your products. This policy outlines our shipping procedures, timelines, rates, and requirements.

All orders are processed and shipped from our distribution centers located in San Francisco (CA), Dallas (TX), and Atlanta (GA). International orders may also ship from our distribution center in Amsterdam, Netherlands.

We strive to dispatch all orders within 1-2 business days of order confirmation. Actual delivery times depend on the shipping method selected and the destination address.

2. DOMESTIC SHIPPING OPTIONS
------------------------------
TechCorp Global offers the following domestic shipping options within the United States:

a) STANDARD SHIPPING (5-7 business days)
   - Available for all eligible products
   - Free for orders over $50
   - $5.99 flat rate for orders under $50
   - Tracking number provided via email

b) EXPEDITED SHIPPING (2-3 business days)
   - Available for all eligible products
   - $12.99 flat rate regardless of order value
   - Tracking number with real-time updates
   - Signature may be required for orders over $200

c) OVERNIGHT SHIPPING (1 business day)
   - Available for orders placed before 2:00 PM EST
   - $24.99 flat rate
   - Available to addresses within the contiguous 48 states
   - Not available for oversized items or hazardous materials
   - Guaranteed delivery by end of next business day

d) SAME-DAY DELIVERY (select metro areas)
   - Available in: San Francisco, Los Angeles, New York City, Chicago, Dallas, Atlanta, Seattle, Miami
   - Orders must be placed before 10:00 AM local time
   - $34.99 flat rate
   - Delivered by 8:00 PM local time
   - Available only for in-stock items shipping from local distribution center

e) ECONOMY SHIPPING (7-12 business days)
   - $3.99 flat rate
   - Available for non-urgent orders
   - Limited tracking information
   - Not available for fragile or high-value items

3. INTERNATIONAL SHIPPING
----------------------------
TechCorp Global ships to over 120 countries worldwide. International shipping options include:

a) STANDARD INTERNATIONAL (10-21 business days)
   - Rates calculated at checkout based on destination and package weight
   - Tracking available for most destinations
   - Customs duties and import taxes are the responsibility of the recipient
   - TechCorp Global is not responsible for delays caused by customs processing

b) EXPEDITED INTERNATIONAL (5-10 business days)
   - Available to select countries
   - Full tracking with real-time updates
   - Rates calculated at checkout
   - Priority customs processing

c) EXPRESS INTERNATIONAL (2-5 business days)
   - Available via DHL Express and FedEx International Priority
   - Full tracking with guaranteed delivery dates
   - Premium rates apply
   - Best option for time-sensitive international orders

RESTRICTED INTERNATIONAL DESTINATIONS: Due to regulatory requirements, TechCorp Global cannot ship to certain countries or regions. A current list of restricted destinations is available at www.techcorp-global.com/shipping-restrictions.

4. ORDER PROCESSING TIMES
----------------------------
Orders are processed during business days (Monday through Friday, excluding federal holidays).

- Standard orders: Processed within 1-2 business days
- Customized products: Processed within 3-5 business days
- Pre-order items: Shipped on or before the announced release date
- Backordered items: Shipped within 2-4 weeks (customers notified of expected date)
- Enterprise bulk orders: Processing times vary (typically 3-7 business days)

Orders placed after 5:00 PM EST will be processed the following business day. Orders placed on weekends or holidays will be processed on the next business day.

5. SHIPPING RATES AND FEES
-----------------------------
Shipping rates are determined by the following factors:
- Shipping method selected
- Package weight and dimensions
- Destination address
- Product type and handling requirements

FREE SHIPPING PROMOTIONS:
- All domestic orders over $50 qualify for free standard shipping
- TechCorp Premium members receive free expedited shipping on all orders
- Enterprise customers receive negotiated shipping rates per their agreement
- Promotional free shipping offers may apply during special events

OVERSIZED ITEMS: Products exceeding 70 lbs or 130 inches (length + girth) may incur additional surcharges. Affected customers will be contacted before shipment.

6. ORDER TRACKING
------------------
All shipments (except Economy) include tracking information. To track your order:

Step 1: Log in to your TechCorp Global account
Step 2: Navigate to "Order History"
Step 3: Click on the order number
Step 4: Click "Track Shipment" to view real-time tracking information

Alternatively, use the tracking number provided in your shipping confirmation email on the carrier's website.

TRACKING NOTIFICATIONS: Customers will receive email notifications at the following milestones:
- Order confirmed
- Order shipped (with tracking number)
- Out for delivery
- Delivered

SMS tracking notifications are available for customers who opt in via their account settings.

7. DELIVERY ATTEMPTS AND MISSED DELIVERIES
---------------------------------------------
Shipping carriers typically make up to 3 delivery attempts before returning the package.

- After the first missed delivery, a door tag with instructions will be left
- Customers can reschedule delivery or arrange pickup at a local carrier facility
- Packages not claimed within 7 business days will be returned to TechCorp Global
- Return shipping costs for undelivered packages may be deducted from any refund
- Customers may authorize signature-free delivery through their carrier account

For high-value orders (over $500), signature is required and cannot be waived.

8. SHIPPING RESTRICTIONS
--------------------------
The following restrictions apply to shipping:

- Lithium battery products (smartphones, laptops) must ship via ground transportation
- Hazardous materials cannot be shipped via air freight
- Certain products may be restricted in specific states or countries
- PO Boxes: Standard and Economy shipping only (no expedited or overnight)
- APO/FPO addresses: Standard shipping only (10-21 business days)
- Freight items (large appliances, furniture) require special scheduling

9. ADDRESS REQUIREMENTS
--------------------------
To ensure successful delivery:

- Provide a complete street address (no abbreviations for street type)
- Include apartment, suite, or unit numbers where applicable
- Verify city, state, and ZIP code accuracy
- For business addresses, include company name and attention line
- International orders must include full postal code and country

TechCorp Global is not responsible for delays or misdeliveries caused by incorrect or incomplete address information. Address changes after an order has shipped may incur a $10 redirect fee.

10. LOST OR DAMAGED SHIPMENTS
-------------------------------
If your shipment is lost or arrives damaged:

LOST PACKAGES:
- Contact Customer Service within 30 days of the expected delivery date
- We will initiate a trace with the shipping carrier
- If the package cannot be located within 10 business days, a replacement or full refund will be issued
- Packages marked as "delivered" but not received should be reported within 48 hours

DAMAGED PACKAGES:
- Document the damage with photos before discarding packaging
- Contact Customer Service within 48 hours of delivery
- A prepaid return label will be provided
- Replacement or refund will be processed upon carrier inspection
- Do not discard damaged products until instructed by Customer Service

11. EXPEDITED AND SAME-DAY DELIVERY
--------------------------------------
For time-critical orders, our expedited and same-day options provide guaranteed delivery windows.

SAME-DAY DELIVERY DETAILS:
- Orders placed before 10:00 AM local time in eligible metro areas
- Delivery between 2:00 PM and 8:00 PM local time
- Real-time tracking with driver location
- Contactless delivery option available
- $34.99 flat rate per order
- Available for items under 50 lbs

HOLIDAY SAME-DAY: Same-day delivery is not available on federal holidays, Thanksgiving Day, Christmas Day, or New Year's Day.

12. ENTERPRISE AND BULK SHIPPING
-----------------------------------
Enterprise customers benefit from customized shipping solutions:

- Dedicated account manager for shipping coordination
- Volume-based rate discounts (up to 40% off standard rates)
- Scheduled recurring shipments
- White-label shipping (TechCorp packaging removed)
- Integration with enterprise procurement systems
- Consolidated shipments for multi-location deliveries
- Priority processing and fulfillment

Contact enterprise-sales@techcorp-global.com for custom shipping agreements.

13. HOLIDAY SHIPPING SCHEDULE
-------------------------------
During the holiday season (November 15 through December 31), the following adjusted schedules apply:

- Standard shipping: Add 2-3 additional business days
- Expedited shipping: Add 1 additional business day
- Overnight shipping: No change (order by 12:00 PM EST for next-day)
- Same-day delivery: Available until December 23

HOLIDAY SHIPPING DEADLINES (for Christmas delivery):
- Economy: Order by December 5
- Standard: Order by December 12
- Expedited: Order by December 18
- Overnight: Order by December 22
- Same-day: Order by December 23 (eligible areas only)

14. CONTACT INFORMATION
-------------------------
Shipping Support Phone: 1-800-TECH-SHIP (1-800-832-4744)
Email: shipping@techcorp-global.com
Live Chat: Available on www.techcorp-global.com (24/7)

For enterprise shipping inquiries: enterprise-shipping@techcorp-global.com
""",

    # -----------------------------------------------------------------------
    # 3. WARRANTY POLICY
    # -----------------------------------------------------------------------
    "warranty_policy.txt": """
TECHCORP GLOBAL — WARRANTY POLICY
====================================
Document Version: 5.1 | Effective Date: January 1, 2026 | Department: Quality Assurance

TABLE OF CONTENTS
-----------------
1. Overview
2. Standard Warranty Coverage
3. Extended Warranty Plans
4. What Is Covered
5. What Is Not Covered
6. How to File a Warranty Claim
7. Warranty Repair Process
8. Replacement Policy Under Warranty
9. Warranty Transfer
10. International Warranty
11. Enterprise Warranty Programs
12. Contact Information

1. OVERVIEW
-----------
TechCorp Global stands behind the quality and reliability of every product we sell. Our warranty program provides comprehensive coverage against manufacturing defects and hardware failures, giving you peace of mind with every purchase.

This warranty is provided in addition to your statutory rights as a consumer. Nothing in this warranty policy limits or affects your legal rights under applicable consumer protection laws.

All TechCorp Global products come with a standard manufacturer's warranty. Extended warranty plans are available for additional coverage and benefits.

2. STANDARD WARRANTY COVERAGE
-------------------------------
Standard warranty periods by product category:

- Smartphones: 1 year from date of purchase
- Laptops and Computers: 2 years from date of purchase
- Tablets: 1 year from date of purchase
- Accessories (keyboards, mice, chargers): 6 months from date of purchase
- Smart Home Devices: 1 year from date of purchase
- Enterprise Servers and Networking Equipment: 3 years from date of purchase
- Monitors and Displays: 2 years from date of purchase (includes dead pixel coverage after 5+ dead pixels)
- Audio Equipment: 1 year from date of purchase
- Wearable Devices: 1 year from date of purchase
- Printers and Scanners: 1 year from date of purchase

The warranty period begins on the date of purchase as indicated on the original receipt or order confirmation.

3. EXTENDED WARRANTY PLANS
----------------------------
TechCorp Global offers three tiers of extended warranty:

a) TECHCARE BASIC ($49.99 - $99.99)
   - Extends standard warranty by 1 additional year
   - Covers manufacturing defects and hardware failures
   - Standard repair turnaround (10-14 business days)
   - Phone and email support
   - Available for purchase within 30 days of product purchase

b) TECHCARE PLUS ($99.99 - $199.99)
   - Extends standard warranty by 2 additional years
   - Covers manufacturing defects, hardware failures, and accidental damage (1 claim per year)
   - Expedited repair turnaround (5-7 business days)
   - Priority phone, email, and chat support
   - Includes one free battery replacement (for applicable devices)
   - Available for purchase within 30 days of product purchase

c) TECHCARE PREMIUM ($199.99 - $399.99)
   - Extends standard warranty by 3 additional years
   - Covers manufacturing defects, hardware failures, accidental damage (2 claims per year), and theft protection
   - Express repair turnaround (3-5 business days) with loaner device option
   - 24/7 dedicated phone support with priority queue
   - Includes two free battery replacements
   - Annual device health check and optimization
   - Available for purchase within 60 days of product purchase

Extended warranty plans can be purchased at the time of product purchase or within the specified enrollment window. Plans cannot be purchased after the enrollment window has closed.

4. WHAT IS COVERED
--------------------
The standard warranty covers:

- Manufacturing defects in materials and workmanship
- Hardware component failures under normal use conditions
- Battery defects (battery capacity falling below 80% within warranty period)
- Display defects (dead pixels exceeding manufacturer tolerance)
- Connectivity issues caused by hardware failure (WiFi, Bluetooth, cellular)
- Charging port defects
- Speaker and microphone hardware failures
- Sensor malfunctions (accelerometer, gyroscope, proximity sensor)
- Software issues directly caused by hardware defects
- Motherboard and processor failures
- Storage drive failures (SSD, HDD)
- RAM defects
- Power supply unit failures

5. WHAT IS NOT COVERED
------------------------
The following are excluded from standard warranty coverage:

- Physical damage from drops, impacts, or crushing
- Water or liquid damage (unless device is rated for water resistance and damage occurred within rated parameters)
- Damage from unauthorized repairs or modifications
- Damage from use with non-TechCorp approved accessories
- Cosmetic damage (scratches, dents) that does not affect functionality
- Software issues not caused by hardware defects
- Virus or malware damage
- Damage from power surges or electrical events (unless connected to TechCorp surge protector)
- Normal wear and tear
- Theft or loss
- Damage from natural disasters
- Products with tampered or removed serial numbers
- Products purchased from unauthorized resellers
- Consumable parts (screen protectors, stylus tips, printer cartridges)
- Damage resulting from failure to follow product instructions

6. HOW TO FILE A WARRANTY CLAIM
----------------------------------
Step 1: Verify your product is within the warranty period by checking your order history at www.techcorp-global.com/account
Step 2: Contact TechCorp Support via phone (1-800-TECH-CORP), email (warranty@techcorp-global.com), or live chat
Step 3: Provide your product serial number, proof of purchase, and a detailed description of the issue
Step 4: Our support team will attempt to resolve the issue via troubleshooting
Step 5: If the issue cannot be resolved remotely, a warranty claim will be created
Step 6: You will receive a prepaid shipping label and instructions for sending the product for repair
Step 7: Ship the product using the provided label within 14 days
Step 8: Receive repair status updates via email throughout the process
Step 9: Repaired or replaced product will be shipped back to you

IMPORTANT: Do not send products for warranty service without first obtaining a Return Merchandise Authorization (RMA) number. Products received without an RMA number may be refused or delayed.

7. WARRANTY REPAIR PROCESS
-----------------------------
Once your product is received at our service center:

- Initial inspection: 1-2 business days
- Diagnostic testing: 1-3 business days
- Repair execution: 3-7 business days
- Quality assurance testing: 1-2 business days
- Return shipping: 2-5 business days

Total estimated turnaround: 10-14 business days (standard), 5-7 business days (TechCare Plus), 3-5 business days (TechCare Premium)

Repairs are performed using genuine TechCorp parts. Repaired products retain their original warranty coverage for the remainder of the warranty period, or 90 days from repair completion, whichever is longer.

If a product cannot be repaired, TechCorp Global will provide a replacement unit of equal or greater value at no cost.

8. REPLACEMENT POLICY UNDER WARRANTY
---------------------------------------
Products may be replaced rather than repaired under the following conditions:

- The product has the same defect recur three or more times
- The repair cost exceeds 70% of the product's current retail value
- Replacement parts are no longer available
- The product is within 30 days of purchase (immediate replacement)
- The product poses a safety concern

Replacement products come with a new warranty period equal to the original warranty length or the remaining warranty period, whichever is longer.

Replaced products become the property of TechCorp Global. Customer data should be backed up before returning any product for service.

9. WARRANTY TRANSFER
----------------------
Standard warranties are transferable to new owners under the following conditions:

- The product must still be within the original warranty period
- The original purchaser must initiate the transfer via their TechCorp account
- The new owner must create a TechCorp Global account and register the product
- A warranty transfer fee of $25 applies for consumer products
- Enterprise warranties are generally non-transferable unless specified in the enterprise agreement
- Transfer must be completed within 30 days of ownership change

Extended warranty plans (TechCare) are non-transferable.

10. INTERNATIONAL WARRANTY
----------------------------
TechCorp Global products come with international warranty coverage in all countries where TechCorp has authorized service centers. However:

- Warranty service will be provided using locally available parts and standards
- Products purchased in one region and serviced in another may have different repair timelines
- Voltage-related issues from using products in countries with different electrical standards are not covered
- Shipping costs for international warranty claims may apply
- Some extended warranty features may not be available in all countries

A list of authorized international service centers is available at www.techcorp-global.com/service-centers.

11. ENTERPRISE WARRANTY PROGRAMS
-----------------------------------
Enterprise customers have access to specialized warranty programs:

- On-site repair service (technician dispatched to your location within 4-24 hours)
- Hot-swap replacement (replacement device shipped before defective unit is returned)
- Dedicated warranty support line with guaranteed response times
- Fleet health monitoring and proactive failure detection
- Customizable warranty terms based on deployment requirements
- Volume warranty pricing
- Asset management and warranty tracking portal

Contact enterprise-support@techcorp-global.com for enterprise warranty information.

12. CONTACT INFORMATION
-------------------------
Warranty Support Phone: 1-800-TECH-WARR (1-800-832-4927)
Email: warranty@techcorp-global.com
Live Chat: Available on www.techcorp-global.com (24/7)
Service Center Locator: www.techcorp-global.com/service-centers
""",

    # -----------------------------------------------------------------------
    # 4. PRODUCT MANUAL — SMARTPHONE
    # -----------------------------------------------------------------------
    "product_manual_smartphone.txt": """
TECHCORP GLOBAL — PRODUCT MANUAL
===================================
TechCorp Nova X1 Smartphone
Model: TCN-X1-2026 | Manual Version: 2.0

TABLE OF CONTENTS
-----------------
1. Package Contents
2. Device Overview
3. Initial Setup
4. Basic Operations
5. Camera System
6. Battery and Charging
7. Connectivity
8. Security Features
9. Display Settings
10. Storage Management
11. Accessibility Features
12. Software Updates
13. Troubleshooting Quick Reference
14. Technical Specifications
15. Safety Information

1. PACKAGE CONTENTS
---------------------
Your TechCorp Nova X1 package includes:
- TechCorp Nova X1 Smartphone
- USB-C to USB-C charging cable (1 meter)
- 45W TechPower fast charger
- SIM ejector tool
- Quick Start Guide
- Safety and Warranty leaflet

If any items are missing from your package, contact TechCorp Customer Service within 48 hours of purchase.

2. DEVICE OVERVIEW
--------------------
The TechCorp Nova X1 features:
- 6.7-inch AMOLED display with 120Hz adaptive refresh rate
- Titanium frame with Gorilla Glass Armor front and back
- Triple camera system (200MP main + 50MP ultrawide + 30MP telephoto)
- Qualcomm Snapdragon 8 Gen 4 processor
- 12GB RAM
- 256GB / 512GB / 1TB storage options
- 5500mAh battery with 45W wired and 15W wireless charging
- IP68 water and dust resistance (submersible up to 1.5 meters for 30 minutes)
- Under-display fingerprint sensor
- Stereo speakers with Dolby Atmos support
- 5G connectivity (Sub-6GHz and mmWave)

PHYSICAL BUTTONS AND PORTS:
- Right side: Power button, Volume up/down buttons
- Bottom: USB-C port, SIM tray slot, primary microphone, speaker
- Top: Secondary microphone, IR blaster
- Left side: Customizable action button

3. INITIAL SETUP
------------------
Step 1: Insert your SIM card using the provided ejector tool. The SIM tray is located on the bottom of the device.
Step 2: Press and hold the power button for 3 seconds to turn on the device.
Step 3: Select your preferred language and region.
Step 4: Connect to a WiFi network or use mobile data for setup.
Step 5: Sign in with your TechCorp ID or create a new account.
Step 6: Accept the terms of service and privacy policy.
Step 7: Set up security (fingerprint, face recognition, PIN, or pattern).
Step 8: Choose whether to transfer data from an old device using TechCorp MigrateEasy.
Step 9: Customize your home screen layout and notification preferences.
Step 10: Complete setup and explore the TechCorp Nova X1.

DATA TRANSFER: TechCorp MigrateEasy supports data transfer from both Android and iOS devices. Transfer includes contacts, messages, photos, apps, and settings. Connect both devices to the same WiFi network for wireless transfer, or use a USB-C to USB-C cable for faster wired transfer.

4. BASIC OPERATIONS
---------------------
GESTURES:
- Swipe up from bottom: Go to home screen
- Swipe up and hold: Open recent apps
- Swipe from either edge: Go back
- Swipe down from top: Notification panel
- Swipe down twice: Quick settings
- Double-tap power button: Open camera
- Long-press power button: Voice assistant

CUSTOMIZABLE ACTION BUTTON:
The action button on the left side can be configured for quick access to:
- Flashlight
- Camera
- Voice recorder
- Silent mode toggle
- Any installed application

Configure via Settings > Action Button > Customize.

NOTIFICATION MANAGEMENT:
- Access all notifications by swiping down from the top
- Long-press a notification to manage channel settings
- Group notifications by app or conversation
- Priority notifications bypass Do Not Disturb mode
- Schedule notification summaries at set times

5. CAMERA SYSTEM
------------------
MAIN CAMERA (200MP):
- Pixel-binning technology for enhanced low-light performance (12.5MP output)
- Optical Image Stabilization (OIS)
- Pro mode with manual controls (ISO, shutter speed, white balance, focus)
- Night mode with AI scene detection
- 8K video recording at 30fps, 4K at 60fps/120fps

ULTRAWIDE CAMERA (50MP):
- 120-degree field of view
- Auto-distortion correction
- Macro mode (focus distance as close as 2cm)

TELEPHOTO CAMERA (30MP):
- 3x optical zoom, up to 30x digital zoom
- OIS for stable zoomed shots
- Space Zoom with AI enhancement

FRONT CAMERA (32MP):
- Under-display selfie camera
- Portrait mode with background blur
- 4K video recording at 60fps
- Face recognition support

CAMERA MODES:
- Photo, Video, Portrait, Night, Pro, Panorama, Slow Motion, Time-Lapse, Food, Document Scanner, AR Stickers

6. BATTERY AND CHARGING
--------------------------
BATTERY SPECIFICATIONS:
- 5500mAh capacity
- 45W wired fast charging (0 to 100% in approximately 55 minutes)
- 15W wireless charging (Qi2 compatible)
- 5W reverse wireless charging
- Estimated battery life: Up to 14 hours screen-on time

CHARGING GUIDELINES:
- Use the included 45W TechPower charger for optimal charging speed
- Third-party chargers must be USB-PD 3.0 compatible for fast charging
- Wireless charging requires a Qi2-compatible charging pad
- Optimal charging temperature: 50°F to 95°F (10°C to 35°C)
- Avoid charging in extreme temperatures
- Battery health feature limits charge to 80% when enabled to extend battery lifespan

BATTERY SAVING MODES:
- Adaptive Battery: Uses AI to limit power to infrequently used apps
- Power Saving Mode: Reduces performance and limits background activity (adds 2-3 hours)
- Ultra Power Saving Mode: Essential functions only (adds 6-8 hours)
- Scheduled Power Saving: Automatically enables based on time or battery level

7. CONNECTIVITY
-----------------
- 5G: Sub-6GHz and mmWave support
- WiFi 7 (802.11be): Tri-band support
- Bluetooth 5.4: LE Audio support
- NFC: Contactless payments and data transfer
- UWB (Ultra-Wideband): Precise spatial awareness and device location
- IR Blaster: Control TVs and appliances
- USB-C 3.2: 10Gbps data transfer, video output (DisplayPort Alt Mode)
- Satellite SOS: Emergency messaging in areas without cellular coverage

8. SECURITY FEATURES
-----------------------
- Under-display fingerprint sensor (ultrasonic, works with wet fingers)
- 3D Face Recognition (infrared-based, works in low light)
- Secure Folder: Encrypted space for private apps and files
- TechCorp Knox security platform (hardware-level protection)
- Monthly security updates
- Find My Device: Remote locate, lock, and erase
- Privacy Dashboard: Monitor app permissions and data access
- App sandboxing and permission management

9. DISPLAY SETTINGS
---------------------
- Adaptive refresh rate: Automatically adjusts between 1Hz and 120Hz
- Color modes: Vivid, Natural, Custom (adjustable color temperature and RGB)
- Always-On Display: Clock, notifications, and widgets on standby screen
- Blue light filter: Scheduled or manual activation
- Screen resolution: WQHD+ (3088 x 1440) or FHD+ (2316 x 1080) for battery saving
- Touch sensitivity: Adjustable for screen protector compatibility
- One-handed mode: Shrink display for easy single-hand operation

10. STORAGE MANAGEMENT
-------------------------
- Internal storage: 256GB / 512GB / 1TB (no microSD expansion)
- System occupies approximately 25GB
- Automatic storage optimization with smart cleanup
- Cloud backup via TechCorp Cloud (5GB free, upgradable to 200GB/$2.99/mo, 2TB/$9.99/mo)
- USB OTG support for external storage devices
- File sharing: TechShare (Apple AirDrop equivalent), Bluetooth, WiFi Direct, NFC

11. ACCESSIBILITY FEATURES
-----------------------------
- TalkBack screen reader with gesture navigation
- Voice Access for hands-free control
- Live Transcribe for real-time speech-to-text
- Sound Amplifier for hearing assistance
- Color adjustment and color inversion for visual impairments
- Magnification gestures for screen zoom
- Switch Access for alternative input devices
- Hearing aid compatibility (M3/T4 rating)

12. SOFTWARE UPDATES
----------------------
TechCorp Nova X1 is guaranteed to receive:
- 5 years of major OS updates
- 6 years of security updates

Updates are delivered over-the-air (OTA). To check for updates: Settings > System > Software Update > Check for Updates.

We recommend keeping your device on the latest software version for optimal performance and security.

13. TROUBLESHOOTING QUICK REFERENCE
--------------------------------------
Issue: Device won't turn on
Solution: Press and hold power button for 15 seconds for forced restart. If unresponsive, charge for at least 30 minutes using wired charger, then retry.

Issue: Touchscreen unresponsive
Solution: Remove screen protector if recently applied. Try forced restart (Power + Volume Down for 10 seconds). Boot into safe mode to test.

Issue: Battery draining quickly
Solution: Check battery usage in Settings > Battery. Disable unused features (5G, Bluetooth, Location). Enable Adaptive Battery. Check for rogue apps consuming background power.

Issue: Camera not focusing
Solution: Clean camera lens. Restart camera app. Clear camera app cache. Check for software updates.

Issue: WiFi connection problems
Solution: Toggle WiFi off/on. Forget network and reconnect. Reset network settings (Settings > General > Reset > Reset Network Settings). Check router compatibility.

Issue: Device overheating
Solution: Remove case temporarily. Close resource-intensive apps. Avoid using while charging. Move to cooler environment. If persistent, contact TechCorp Support.

14. TECHNICAL SPECIFICATIONS
------------------------------
Processor: Qualcomm Snapdragon 8 Gen 4 (4nm)
RAM: 12GB LPDDR5X
Storage: 256GB / 512GB / 1TB UFS 4.0
Display: 6.7" Dynamic AMOLED 2X, 3088x1440, 120Hz, 2600 nits peak brightness
Rear Camera: 200MP f/1.7 OIS + 50MP f/2.2 ultrawide + 30MP f/2.4 3x telephoto OIS
Front Camera: 32MP f/2.2 under-display
Battery: 5500mAh, 45W wired, 15W wireless, 5W reverse wireless
OS: TechOS 6.0 (Android 16-based)
Dimensions: 162.3 x 76.2 x 7.6 mm
Weight: 195g
Water Resistance: IP68
Colors: Obsidian Black, Lunar Silver, Ocean Blue, Forest Green

15. SAFETY INFORMATION
------------------------
- Do not disassemble or modify the device
- Use only TechCorp-approved chargers and accessories
- Keep away from strong magnetic fields
- Do not expose to extreme temperatures (below -4°F/-20°C or above 113°F/45°C)
- Discontinue use and contact support if the battery swells
- Contains small parts; keep away from children under 3 years
- SAR values comply with FCC and international standards
""",

    # -----------------------------------------------------------------------
    # 5. PRODUCT MANUAL — LAPTOP
    # -----------------------------------------------------------------------
    "product_manual_laptop.txt": """
TECHCORP GLOBAL — PRODUCT MANUAL
===================================
TechCorp ProBook Ultra 16
Model: TCP-UL16-2026 | Manual Version: 1.5

TABLE OF CONTENTS
-----------------
1. Package Contents
2. Device Overview
3. Initial Setup
4. Keyboard and Trackpad
5. Display Features
6. Performance and Thermal Management
7. Battery and Power Management
8. Connectivity and Ports
9. Audio System
10. Security and Privacy
11. Storage and Memory
12. Software and Operating System
13. Maintenance and Care
14. Troubleshooting
15. Technical Specifications

1. PACKAGE CONTENTS
---------------------
Your TechCorp ProBook Ultra 16 package includes:
- TechCorp ProBook Ultra 16 Laptop
- 140W USB-C Power Adapter with detachable cable
- USB-C to USB-A adapter
- Microfiber cleaning cloth
- Quick Start Guide
- Safety and Warranty documentation

2. DEVICE OVERVIEW
--------------------
The TechCorp ProBook Ultra 16 is a premium professional laptop designed for creative professionals, developers, and enterprise users who demand top-tier performance and reliability.

KEY FEATURES:
- 16-inch Mini-LED display with 3456 x 2234 resolution
- Up to 1600 nits sustained brightness, 3200 nits peak HDR
- Apple M-series competitive TechCorp T4 processor (16-core CPU, 40-core GPU)
- Up to 64GB unified memory
- Up to 4TB SSD storage
- Thunderbolt 5 connectivity
- 22-hour battery life (video playback)
- CNC machined aluminum chassis
- Weight: 2.14 kg (4.72 lbs)

3. INITIAL SETUP
------------------
Step 1: Open the lid to power on the laptop automatically.
Step 2: Select your country, language, and region.
Step 3: Connect to a WiFi network.
Step 4: Sign in with your TechCorp ID or create a new account.
Step 5: Configure privacy settings and data sharing preferences.
Step 6: Set up fingerprint authentication using the Touch ID sensor.
Step 7: Choose to migrate data from another computer or set up as new.
Step 8: Select your preferred appearance (Light, Dark, or Auto).
Step 9: Complete setup and begin using your ProBook Ultra 16.

MIGRATION OPTIONS: Use TechCorp Migration Assistant to transfer files, settings, and applications from a previous TechCorp laptop, Windows PC, or from a Time Machine backup. Connect both computers to the same network or use a direct Thunderbolt cable connection for fastest transfer speeds.

4. KEYBOARD AND TRACKPAD
---------------------------
KEYBOARD:
- Full-size backlit keyboard with ambient light sensor
- 1.5mm key travel for comfortable typing
- Function row with context-adaptive touch strip
- Dedicated keys: Emoji, Dictation, Do Not Disturb, Spotlight Search
- Keyboard backlight: 16-level brightness adjustment
- Spill-resistant design (up to 60ml liquid)

TRACKPAD:
- Force Touch trackpad (largest in class: 160mm x 110mm)
- Haptic feedback with adjustable click pressure
- Multi-touch gestures:
  * Two-finger scroll and pinch-to-zoom
  * Three-finger drag
  * Four-finger swipe for desktop switching
  * Force click for Quick Look and definitions
- Precision: Sub-pixel accuracy with palm rejection

5. DISPLAY FEATURES
----------------------
- 16-inch Mini-LED backlit display
- Resolution: 3456 x 2234 (254 PPI)
- Refresh rate: ProMotion adaptive 24Hz - 120Hz
- Color accuracy: DCI-P3 wide color gamut, factory calibrated (Delta E < 1)
- Brightness: 1000 nits sustained SDR, 1600 nits sustained HDR, 3200 nits peak HDR
- Contrast ratio: 1,000,000:1
- True Tone technology for adaptive white balance
- Anti-reflective coating
- Nano-texture display option (reduces glare in bright environments)

DISPLAY CALIBRATION: For professional color-critical work, the display supports custom ICC profiles. Access via Settings > Displays > Color Profile. The factory calibration profile meets industry standards for photography, videography, and graphic design.

6. PERFORMANCE AND THERMAL MANAGEMENT
-----------------------------------------
PROCESSOR: TechCorp T4 chip
- 16-core CPU (8 performance cores + 8 efficiency cores)
- 40-core GPU
- 16-core Neural Engine
- Hardware-accelerated ray tracing
- 273GB/s memory bandwidth

THERMAL SYSTEM:
- Dual-fan cooling system with vapor chamber
- Smart ventilation through aluminum chassis
- Adaptive thermal management:
  * Quiet mode: Reduces fan noise for office environments
  * Balanced mode: Default setting for typical workloads
  * Performance mode: Maximum performance for sustained heavy workloads
  * Customize via Settings > Energy & Performance

PERFORMANCE BENCHMARKS:
- Geekbench 6: Single-core ~3,200, Multi-core ~22,000
- GPU compute: 85 TFLOPS
- Supports up to 3 external displays simultaneously

7. BATTERY AND POWER MANAGEMENT
----------------------------------
BATTERY:
- 100Wh lithium-polymer battery
- Video playback: Up to 22 hours
- Web browsing: Up to 18 hours
- Professional workloads (code compilation, video editing): Up to 10 hours

CHARGING:
- 140W USB-C charging (0 to 50% in 30 minutes)
- Compatible with any USB-C PD charger (min 30W)
- MagSafe 4 charging port (supports up to 140W)

POWER MANAGEMENT:
- Optimized Battery Charging: Learns your charging habits and waits to charge past 80%
- Low Power Mode: Extends battery by reducing system performance
- Battery Health Management: Automatically manages charging to extend battery lifespan
- Power Nap: Downloads updates and syncs data while sleeping

8. CONNECTIVITY AND PORTS
----------------------------
LEFT SIDE:
- MagSafe 4 charging port
- 2x Thunderbolt 5 (USB-C) ports (supports 80Gbps data, DisplayPort 2.1, up to 240W charging)

RIGHT SIDE:
- 1x Thunderbolt 5 (USB-C) port
- HDMI 2.1 port (supports 8K@30Hz or 4K@240Hz)
- SDXC card slot (UHS-III, 624MB/s)
- 3.5mm headphone jack (supports high-impedance headphones up to 600 ohms)

WIRELESS:
- WiFi 7 (802.11be): Tri-band, up to 5.8 Gbps
- Bluetooth 5.4 with LE Audio
- AirDrop / TechShare for local file sharing

9. AUDIO SYSTEM
-----------------
- Six-speaker sound system with force-cancelling woofers
- Spatial Audio with dynamic head tracking (compatible headphones required)
- Studio-quality three-microphone array with directional beamforming
- High-fidelity audio playback (24-bit/192kHz)
- Dolby Atmos support
- Advanced noise cancellation for video calls

10. SECURITY AND PRIVACY
---------------------------
- Touch ID fingerprint sensor (built into power button)
- TechCorp T4 Secure Enclave for encrypted key storage
- Hardware-verified secure boot
- FileVault 2 full-disk encryption (AES-256)
- Lockdown Mode for extreme security needs
- Camera indicator light (hardware-controlled, cannot be overridden by software)
- Microphone disconnect: Hardware disconnects microphone when lid is closed
- Find My support with offline finding
- Remote lock and erase capability

11. STORAGE AND MEMORY
-------------------------
MEMORY:
- 32GB or 64GB unified memory
- High-bandwidth connection to T4 chip
- Available to CPU, GPU, and Neural Engine simultaneously

STORAGE:
- 512GB, 1TB, 2TB, or 4TB SSD
- Sequential read: Up to 7.4 GB/s
- Sequential write: Up to 6.8 GB/s
- Hardware encryption (AES-256-XTS)
- Storage not user-upgradable after purchase

12. SOFTWARE AND OPERATING SYSTEM
------------------------------------
- Ships with TechOS Desktop 6.0
- Pre-installed productivity suite: TechPages, TechNumbers, TechSlides
- Development tools: Xcode-compatible TechDev IDE included
- Virtual machine support for running Windows and Linux
- Containerized development environments supported
- 5 years of major OS updates guaranteed

13. MAINTENANCE AND CARE
---------------------------
CLEANING:
- Power off and disconnect all cables before cleaning
- Use the provided microfiber cloth to clean the display
- Do not use household cleaners, aerosols, or abrasives
- For stubborn marks, slightly dampen the cloth with water (70% isopropyl alcohol for exterior)
- Clean keyboard with compressed air

BATTERY CARE:
- Store between 50°F and 95°F (10°C to 35°C)
- If storing for extended periods, charge to 50% and power off
- Avoid leaving plugged in at 100% for weeks at a time
- Use Optimized Battery Charging feature

GENERAL:
- Do not place heavy objects on the closed laptop
- Ensure ventilation openings are not blocked
- Use on a hard, flat surface for optimal thermal performance
- Transport in a padded case or sleeve

14. TROUBLESHOOTING
---------------------
Issue: Laptop won't start
Solution: Ensure power adapter is connected. Try pressing and holding the power button for 10 seconds. If unresponsive, perform an SMC reset: Disconnect power, wait 15 seconds, reconnect, wait 5 seconds, then press the power button.

Issue: External display not detected
Solution: Verify cable compatibility (must support Thunderbolt or HDMI as appropriate). Try a different port. Check display settings in Settings > Displays. Reset NVRAM (restart and hold Option+Command+P+R for 20 seconds).

Issue: WiFi connectivity issues
Solution: Toggle WiFi off/on. Forget the network in Settings > WiFi > Advanced and reconnect. Reset network settings. Update to the latest OS version.

Issue: Performance seems slow
Solution: Check Activity Monitor for resource-heavy processes. Ensure adequate free storage (at least 20% free). Restart the laptop. Check thermal mode (ensure not in Quiet mode for heavy workloads). Reset SMC.

Issue: Battery not charging
Solution: Check the MagSafe or USB-C connection. Try a different port. Verify the power adapter with another device. Reset SMC. Check Battery Health in Settings > Battery.

Issue: Keyboard or trackpad issues
Solution: Clean with compressed air. Check for software updates. Reset SMC. Test in a different user account to rule out software issues.

15. TECHNICAL SPECIFICATIONS
------------------------------
Processor: TechCorp T4 (16-core CPU, 40-core GPU, 16-core Neural Engine)
Memory: 32GB or 64GB unified LPDDR5X
Storage: 512GB / 1TB / 2TB / 4TB NVMe SSD
Display: 16" Mini-LED, 3456x2234, 120Hz ProMotion, DCI-P3
Battery: 100Wh, up to 22 hours video playback
Charging: 140W MagSafe 4 or USB-C PD
Ports: 3x Thunderbolt 5, HDMI 2.1, SDXC, 3.5mm audio, MagSafe 4
WiFi: WiFi 7 (802.11be)
Bluetooth: 5.4
Camera: 1080p FaceTime camera with Center Stage
Audio: 6-speaker system, 3-mic array, Dolby Atmos
Dimensions: 355.7 x 248.1 x 16.8 mm
Weight: 2.14 kg (4.72 lbs)
Colors: Space Black, Silver
""",

    # -----------------------------------------------------------------------
    # 6. TROUBLESHOOTING GUIDE
    # -----------------------------------------------------------------------
    "troubleshooting_guide.txt": """
TECHCORP GLOBAL — TROUBLESHOOTING GUIDE
==========================================
Document Version: 3.3 | Effective Date: January 1, 2026 | Department: Technical Support

TABLE OF CONTENTS
-----------------
1. Introduction
2. Before You Begin
3. Smartphone Troubleshooting
4. Laptop Troubleshooting
5. Connectivity Issues
6. Account and Software Issues
7. Peripheral and Accessory Issues
8. Performance Optimization
9. Data Recovery
10. When to Contact Support
11. Remote Support Sessions
12. Contact Information

1. INTRODUCTION
-----------------
This guide provides comprehensive troubleshooting steps for common issues encountered with TechCorp Global products. Before contacting customer support, we recommend following the relevant troubleshooting steps in this guide, as many issues can be resolved quickly without professional assistance.

Each section is organized by product category and issue type. Follow the steps in order — they progress from simple fixes to more advanced solutions.

2. BEFORE YOU BEGIN
---------------------
Before troubleshooting any issue:
a) Ensure your device is running the latest software version
b) Back up important data before performing any reset procedures
c) Note your device model number and serial number (found in Settings > About)
d) Record any error messages or codes displayed
e) Note when the issue first occurred and any changes made before it started

GENERAL RESET PROCEDURES:
- Soft Reset (all devices): Restart the device normally via the power menu
- Force Restart (smartphones): Press and hold Power + Volume Down for 10 seconds
- Force Restart (laptops): Press and hold Power for 10 seconds
- Safe Mode (smartphones): Power off, then hold Power + Volume Down until logo appears
- Safe Mode (laptops): Restart while holding Shift key
- Factory Reset: Settings > System > Reset > Factory Reset (WARNING: erases all data)

3. SMARTPHONE TROUBLESHOOTING
-------------------------------
3.1 DISPLAY ISSUES

Problem: Screen flickering
Steps:
1. Adjust brightness manually (disable auto-brightness temporarily)
2. Check for software updates
3. Boot into Safe Mode to test (if flickering stops, a third-party app is the cause)
4. Clear display cache: Settings > Apps > System UI > Clear Cache
5. Perform a factory reset as last resort
6. If issue persists in Safe Mode, contact support (likely hardware issue)

Problem: Touch screen dead zones
Steps:
1. Remove screen protector
2. Clean screen with microfiber cloth
3. Run touch screen diagnostic: Settings > About > Diagnostic > Touch Test
4. Calibrate touch screen: Settings > Display > Touch Sensitivity > Calibrate
5. Factory reset
6. Contact support if issue persists

Problem: Screen burn-in
Steps:
1. Enable screen saver and reduce screen timeout
2. Use Dark Mode to reduce OLED stress
3. Run built-in screen refresh: Settings > Display > Screen Refresh
4. Reduce brightness to below 70%
5. Rotate static content regularly
Note: Mild burn-in may improve over time with varied content display

3.2 AUDIO ISSUES

Problem: No sound or distorted sound
Steps:
1. Check volume level and ensure not in Silent or Vibrate mode
2. Check for debris in speaker grilles (clean with soft brush)
3. Disable Bluetooth to ensure audio isn't routing to a paired device
4. Test with headphones to isolate speaker vs. system issue
5. Clear media storage cache: Settings > Apps > Media Storage > Clear Cache
6. Test in Safe Mode
7. Factory reset as last resort

Problem: Microphone not working during calls
Steps:
1. Check if a case or accessory is blocking the microphone
2. Clean microphone openings with compressed air
3. Test microphone with voice recorder app
4. Check app permissions: Settings > Privacy > Microphone
5. Disable noise cancellation temporarily
6. Boot in Safe Mode and test
7. Contact support if issue persists

3.3 CAMERA ISSUES

Problem: Camera app crashes or shows black screen
Steps:
1. Force close camera app and reopen
2. Clear camera app cache: Settings > Apps > Camera > Clear Cache
3. Restart device
4. Check if another app is using the camera: Settings > Privacy > Camera
5. Clear camera app data (WARNING: resets camera settings)
6. Update device software
7. Factory reset as last resort

Problem: Blurry photos or focus issues
Steps:
1. Clean camera lens with microfiber cloth
2. Check if camera protector is installed correctly (no misalignment)
3. Tap the subject to set manual focus
4. Disable any third-party camera filters
5. Reset camera settings: Camera app > Settings > Reset
6. Test in Safe Mode
7. Contact support if issue persists (possible OIS hardware issue)

4. LAPTOP TROUBLESHOOTING
----------------------------
4.1 STARTUP ISSUES

Problem: Laptop does not power on
Steps:
1. Ensure the power adapter is connected and the LED indicator is lit
2. Try a different power outlet
3. Disconnect all external devices
4. Perform an SMC reset:
   a. Shut down the laptop
   b. Disconnect the power adapter
   c. Wait 15 seconds
   d. Reconnect the power adapter
   e. Wait 5 seconds
   f. Press the power button
5. Try a NVRAM reset: Restart and hold Option+Command+P+R for 20 seconds
6. If no response, the battery may be fully depleted — charge for at least 1 hour before retrying
7. Contact support if the device still does not power on

Problem: Stuck on boot screen or boot loop
Steps:
1. Force restart (hold Power for 10 seconds)
2. Boot into Recovery Mode: Restart and hold Command+R
3. From Recovery Mode, run Disk Utility > First Aid
4. If unsuccessful, try Internet Recovery: Restart and hold Option+Command+R
5. Reinstall the operating system from Recovery Mode (preserves data)
6. As last resort, erase and reinstall (data loss — backup first if possible)

4.2 PERFORMANCE ISSUES

Problem: System running slowly
Steps:
1. Check Activity Monitor for processes using high CPU or memory
2. Close unnecessary applications and browser tabs
3. Ensure at least 20% of storage is free (check in Settings > Storage)
4. Disable startup items: Settings > Users > Login Items
5. Check thermal mode: Ensure not in Quiet Mode for demanding tasks
6. Reindex Spotlight: Settings > Spotlight > Rebuild Index
7. Reset SMC for thermal management issues
8. Reinstall OS if performance doesn't improve

Problem: Fan running constantly
Steps:
1. Check ambient temperature (ensure laptop is in a cool, well-ventilated area)
2. Check Activity Monitor for CPU-intensive processes
3. Close resource-hungry applications
4. Clean air vents with compressed air
5. Reset SMC
6. Switch to Balanced or Quiet thermal mode
7. If fans run at max speed even at idle after SMC reset, contact support

5. CONNECTIVITY ISSUES
------------------------
5.1 WiFi Problems

Problem: Cannot connect to WiFi
Steps:
1. Toggle WiFi off and on
2. Restart your device
3. Restart your router (unplug for 30 seconds, plug back in)
4. Forget the network and reconnect: Settings > WiFi > [Network] > Forget > Reconnect
5. Reset network settings: Settings > General > Transfer/Reset > Reset Network Settings
6. Check for WiFi interference (move closer to router, away from microwaves/Bluetooth devices)
7. Try connecting to a different WiFi network to test device functionality
8. Update device firmware and router firmware

Problem: WiFi connected but no internet
Steps:
1. Test internet on another device using the same network
2. Flush DNS cache:
   - Smartphone: Toggle Airplane Mode on/off
   - Laptop: Open Terminal > type "sudo dscacheutil -flushcache"
3. Change DNS server: Settings > WiFi > [Network] > DNS > Set to 8.8.8.8, 8.8.4.4
4. Disable VPN if active
5. Contact your Internet Service Provider if issue persists on all devices

5.2 Bluetooth Issues

Problem: Bluetooth device not pairing
Steps:
1. Ensure the accessory is in pairing mode (refer to accessory manual)
2. Toggle Bluetooth off and on
3. Remove old pairings: Settings > Bluetooth > [Device] > Forget
4. Restart both devices
5. Clear Bluetooth cache (smartphones): Settings > Apps > Bluetooth > Clear Cache
6. Ensure devices are within 10 meters with no obstructions
7. Reset network settings
8. Check for firmware updates for the Bluetooth accessory

5.3 Cellular Issues

Problem: No cellular signal or dropped calls
Steps:
1. Toggle Airplane Mode on/off
2. Ensure SIM card is properly seated (remove and reinsert)
3. Check for carrier updates: Settings > General > About
4. Reset network settings
5. Test with a different SIM card to isolate issue
6. Check carrier coverage map for your area
7. Contact carrier for account or network issues

6. ACCOUNT AND SOFTWARE ISSUES
---------------------------------
Problem: Cannot sign in to TechCorp account
Steps:
1. Verify you are using the correct email address
2. Reset password at www.techcorp-global.com/reset-password
3. Check for account lockout (5 consecutive failed attempts triggers a 30-minute lockout)
4. Ensure two-factor authentication device is available
5. Try signing in from a different device or browser
6. Clear browser cache and cookies
7. Contact Account Support at accounts@techcorp-global.com

Problem: App crashes repeatedly
Steps:
1. Force close and reopen the app
2. Clear app cache: Settings > Apps > [App Name] > Clear Cache
3. Check for app updates in the App Store
4. Update device OS
5. Uninstall and reinstall the app
6. Check device storage (apps may crash if storage is critically low)
7. Report the issue to the app developer

7. PERIPHERAL AND ACCESSORY ISSUES
--------------------------------------
Problem: External display not detected
Steps:
1. Check cable connection and try a different port
2. Verify cable type is compatible (Thunderbolt, HDMI, or USB-C with DisplayPort Alt Mode)
3. Try a different cable
4. Check display settings: Settings > Displays > Detect Displays
5. Reset NVRAM on laptops
6. Update display firmware if available
7. Test with a different external display

Problem: External keyboard or mouse not working
Steps:
1. For wireless: Check batteries and ensure device is charged
2. For USB: Try a different USB port
3. For Bluetooth: Remove pairing and re-pair
4. Check accessibility settings that may alter input behavior
5. Test with a different input device
6. Update device drivers or firmware

8. PERFORMANCE OPTIMIZATION
------------------------------
Regular maintenance tasks to keep your TechCorp device running optimally:

WEEKLY:
- Clear browser cache and temporary files
- Close unused apps running in the background
- Review and delete unnecessary photos, videos, and downloads

MONTHLY:
- Update all apps to the latest versions
- Check for OS updates
- Review storage usage and free up space
- Test battery health: Settings > Battery > Battery Health

QUARTERLY:
- Review installed apps and remove unused ones
- Check security settings and update passwords
- Clean device exterior and ports with appropriate tools
- Review cloud storage usage and optimize sync settings

9. DATA RECOVERY
------------------
If you experience data loss:

RECENT DELETIONS:
- Check the Recently Deleted folder (retains files for 30 days)
- Check cloud trash: www.techcorp-global.com/cloud > Trash

BACKUP RESTORATION:
- Restore from TechCorp Cloud backup: Settings > [Your Name] > Cloud > Manage Backups
- Restore from local backup (laptops): Use Time Machine backup
- Selective file recovery: Available through cloud.techcorp-global.com

PROFESSIONAL DATA RECOVERY:
- For hardware failure or severe data loss, contact TechCorp Data Recovery Services
- Do NOT attempt to use software recovery tools on physically damaged drives
- Service fee: Starting at $299 for standard recovery, $599 for complex recovery
- Turnaround: 5-10 business days (expedited: 2-3 business days, additional $200)

10. WHEN TO CONTACT SUPPORT
------------------------------
Contact TechCorp Support if:
- The issue persists after completing all troubleshooting steps
- You see hardware damage (cracked screen, swollen battery, liquid indicators triggered)
- Error messages indicate hardware failure
- The device is under warranty and the issue appears to be a defect
- You are unable to access your account after exhausting self-service options
- You experience a safety concern (overheating, unusual odors, device swelling)

11. REMOTE SUPPORT SESSIONS
------------------------------
TechCorp offers remote support sessions where a technician can view your screen and provide guided assistance:

- Available Monday-Friday 8 AM - 10 PM EST, Saturday-Sunday 9 AM - 6 PM EST
- Schedule via www.techcorp-global.com/support/remote or call 1-800-TECH-CORP
- Sessions typically last 15-45 minutes
- Secure screen sharing with end-to-end encryption
- Technician cannot access files without explicit permission
- Session recording available upon request

12. CONTACT INFORMATION
-------------------------
Technical Support Phone: 1-800-TECH-CORP (1-800-832-4267)
Email: techsupport@techcorp-global.com
Live Chat: Available on www.techcorp-global.com (24/7)
Community Forums: community.techcorp-global.com
Remote Support: www.techcorp-global.com/support/remote
""",

    # -----------------------------------------------------------------------
    # 7. ACCOUNT MANAGEMENT GUIDE
    # -----------------------------------------------------------------------
    "account_management_guide.txt": """
TECHCORP GLOBAL — ACCOUNT MANAGEMENT GUIDE
=============================================
Document Version: 2.9 | Effective Date: January 1, 2026 | Department: Customer Experience

TABLE OF CONTENTS
-----------------
1. Overview
2. Creating a TechCorp Account
3. Account Settings and Profile
4. Two-Factor Authentication
5. Account Security Best Practices
6. Managing Payment Methods
7. Order History and Invoices
8. Registered Devices
9. TechCorp Cloud Storage
10. TechCorp Premium Membership
11. Family Sharing
12. Enterprise Account Management
13. Account Recovery
14. Account Deletion
15. Privacy and Data Management
16. Contact Information

1. OVERVIEW
-----------
Your TechCorp Global account is your central hub for managing purchases, devices, subscriptions, and support. A single TechCorp ID gives you access to all TechCorp services including the online store, cloud storage, device management, premium membership, and customer support.

This guide covers everything you need to know about creating, managing, securing, and using your TechCorp account.

2. CREATING A TECHCORP ACCOUNT
---------------------------------
To create a TechCorp Global account:

Step 1: Visit www.techcorp-global.com/create-account or open Settings > Sign In on any TechCorp device
Step 2: Enter your email address (this becomes your TechCorp ID)
Step 3: Create a strong password (minimum 12 characters, must include uppercase, lowercase, number, and special character)
Step 4: Enter your full name, date of birth, and country
Step 5: Verify your email address by clicking the link sent to your inbox
Step 6: Optionally add a phone number for two-factor authentication
Step 7: Review and accept the Terms of Service and Privacy Policy
Step 8: Your account is now active

REQUIREMENTS:
- Must be 13 years or older (16 in EU countries, or with parental consent)
- One account per email address
- Corporate email addresses can be linked to enterprise accounts
- Account is free; no credit card required for basic account

3. ACCOUNT SETTINGS AND PROFILE
----------------------------------
Access your account settings at www.techcorp-global.com/account or Settings > [Your Name] on any TechCorp device.

EDITABLE PROFILE INFORMATION:
- Display name (shown in reviews and community forums)
- Profile photo
- Email address (requires re-verification)
- Phone number
- Shipping addresses (up to 10 saved addresses)
- Date of birth
- Communication preferences (email, SMS, push notifications)
- Language preference
- Time zone

NOTIFICATION SETTINGS:
- Order updates: Email and/or push notifications
- Shipping notifications: Email and/or SMS
- Promotional offers: Email (opt-in required)
- Security alerts: Always enabled (cannot be disabled)
- Product announcements: Email and/or push
- Support ticket updates: Email and/or push

4. TWO-FACTOR AUTHENTICATION (2FA)
--------------------------------------
TechCorp Global strongly recommends enabling two-factor authentication for enhanced account security.

SUPPORTED 2FA METHODS:
a) SMS Verification: One-time code sent to your phone number
b) Authentication App: Compatible with Google Authenticator, Authy, Microsoft Authenticator
c) Hardware Security Key: FIDO2/WebAuthn compatible keys (YubiKey, TechCorp SecureKey)
d) TechCorp Device Verification: Push notification to a trusted TechCorp device

SETTING UP 2FA:
Step 1: Go to Account Settings > Security > Two-Factor Authentication
Step 2: Choose your preferred method
Step 3: Follow the on-screen setup instructions
Step 4: Save backup recovery codes (10 single-use codes provided)
Step 5: Verify setup by completing a test authentication

BACKUP CODES: Store your 10 backup recovery codes in a secure location. Each code can only be used once. If you exhaust all backup codes, generate new ones from your account settings. If you lose access to your 2FA method and backup codes, you will need to go through the identity verification process to regain account access.

5. ACCOUNT SECURITY BEST PRACTICES
--------------------------------------
- Use a unique, strong password not used on any other service
- Enable two-factor authentication (hardware key recommended for highest security)
- Review active sessions regularly: Account Settings > Security > Active Sessions
- Sign out of unused devices: Account Settings > Security > Devices > Sign Out
- Never share your password or recovery codes
- Be cautious of phishing emails (TechCorp will never ask for your password via email)
- Update your password every 6 months
- Review app permissions: Account Settings > Security > Connected Apps
- Enable login notifications to receive alerts for new sign-ins
- Use Passkeys for passwordless authentication (available on compatible devices)

SUSPICIOUS ACTIVITY:
If you notice unauthorized activity on your account:
1. Change your password immediately
2. Review and revoke active sessions
3. Check for unauthorized purchases or changes
4. Contact Security Support: security@techcorp-global.com
5. Enable enhanced protection: Account Settings > Security > Enhanced Protection

6. MANAGING PAYMENT METHODS
------------------------------
Add, edit, or remove payment methods at Account Settings > Payment Methods.

SUPPORTED PAYMENT METHODS:
- Credit cards: Visa, Mastercard, American Express, Discover
- Debit cards
- PayPal
- TechCorp Store Credit
- Gift Cards
- Bank account (ACH) for US customers
- Apple Pay / Google Pay (on compatible devices)
- Cryptocurrency (Bitcoin, Ethereum) via BitPay integration
- Enterprise invoice billing (enterprise accounts only)

PAYMENT SECURITY:
- All payment information is encrypted using AES-256 encryption
- Card numbers are tokenized and never stored in plain text
- PCI DSS Level 1 compliant
- 3D Secure 2.0 authentication for online transactions
- Transaction limit alerts can be configured per payment method

7. ORDER HISTORY AND INVOICES
---------------------------------
Access your complete purchase history at Account Settings > Order History.

AVAILABLE INFORMATION:
- Order number, date, and status
- Product details and pricing
- Payment method used
- Shipping tracking information
- Downloadable PDF invoices
- Return and refund status

ORDER STATUSES:
- Pending: Order received, awaiting payment confirmation
- Confirmed: Payment processed, preparing for shipment
- Shipped: Package dispatched with tracking number
- Out for Delivery: Package is with the local carrier for final delivery
- Delivered: Package has been delivered
- Cancelled: Order was cancelled before shipment
- Refunded: Refund has been processed

INVOICE MANAGEMENT:
- PDF invoices available for all completed orders
- Enterprise accounts can access consolidated monthly invoices
- Tax-exempt certificates can be uploaded for applicable orders
- Invoice corrections available within 60 days of order

8. REGISTERED DEVICES
------------------------
View and manage all devices linked to your TechCorp account at Account Settings > Devices.

FOR EACH DEVICE YOU CAN:
- View device name, model, serial number, and last active date
- Enable or disable Find My Device
- Remotely lock the device
- Remotely erase the device
- Remove the device from your account
- View warranty status and coverage details
- Schedule service appointments

DEVICE LIMITS:
- Maximum 10 devices per consumer account
- Up to 100 devices per enterprise account
- Devices removed from an account require re-authentication to re-add

9. TECHCORP CLOUD STORAGE
----------------------------
TechCorp Cloud provides seamless backup and sync for all your devices.

STORAGE PLANS:
- Free: 5GB (included with every TechCorp account)
- Basic: 50GB — $0.99/month
- Standard: 200GB — $2.99/month
- Premium: 2TB — $9.99/month
- Family: 2TB shared — $14.99/month (up to 6 family members)
- Enterprise: Custom storage — Contact enterprise sales

WHAT IS BACKED UP:
- Photos and videos (full resolution or optimized)
- Device settings and preferences
- App data and documents
- Messages and call history
- Contacts and calendars
- Passwords and keychain (encrypted)
- Health data

MANAGING CLOUD STORAGE:
- View storage breakdown: Account Settings > Cloud > Storage Management
- Optimize storage: Enable "Optimize Device Storage" to keep full-res photos only in cloud
- Auto-delete old backups: Configurable retention periods
- Selective sync: Choose which folders and categories to sync

10. TECHCORP PREMIUM MEMBERSHIP
-----------------------------------
TechCorp Premium is our loyalty program offering exclusive benefits.

MEMBERSHIP TIERS:
a) PREMIUM ($9.99/month or $99/year):
   - Free expedited shipping on all orders
   - Extended return window (60 days instead of 30)
   - 200GB cloud storage included
   - Priority customer support
   - Early access to new product launches
   - 10% discount on accessories

b) PREMIUM PLUS ($19.99/month or $199/year):
   - All Premium benefits
   - Free overnight shipping
   - 2TB cloud storage included
   - 24/7 dedicated support line
   - 15% discount on accessories
   - Annual device health check
   - Complimentary TechCare Basic on new purchases
   - Access to exclusive Premium Plus events

ENROLLMENT:
- Sign up at www.techcorp-global.com/premium or Account Settings > Membership
- Cancel anytime; benefits continue until end of billing period
- Refund available within first 14 days if no benefits have been used

11. FAMILY SHARING
--------------------
Share purchases and subscriptions with up to 6 family members.

SHARED FEATURES:
- Shared cloud storage (Family plan)
- Shared app and media purchases
- Shared Premium membership benefits
- Family location sharing
- Parental controls for child accounts
- Shared payment method (optional)

SETUP:
Step 1: Account Settings > Family Sharing > Set Up Family
Step 2: Invite family members via email
Step 3: Each member accepts the invitation from their account
Step 4: Configure sharing preferences and parental controls

PARENTAL CONTROLS:
- Screen time limits per app category
- Content restrictions by age rating
- Purchase approval required for minors
- Location sharing always on for child accounts
- Communication safety features

12. ENTERPRISE ACCOUNT MANAGEMENT
-------------------------------------
Enterprise accounts provide centralized management for organizations.

FEATURES:
- Centralized device management with MDM (Mobile Device Management) integration
- Bulk device enrollment and configuration
- Custom app deployment and management
- User provisioning via SSO (SAML 2.0, OIDC) and SCIM
- Role-based access control (Admin, Manager, User)
- Audit logs for all account activities
- Custom security policies
- Dedicated account manager
- Volume licensing for software and services

ENTERPRISE SETUP:
Contact enterprise-sales@techcorp-global.com or visit www.techcorp-global.com/enterprise.

13. ACCOUNT RECOVERY
-----------------------
If you lose access to your account:

FORGOT PASSWORD:
Step 1: Go to www.techcorp-global.com/reset-password
Step 2: Enter your TechCorp ID (email address)
Step 3: Choose recovery method: Email, SMS, or security questions
Step 4: Follow the instructions to create a new password

LOCKED ACCOUNT:
- Accounts are temporarily locked after 5 consecutive failed login attempts
- Wait 30 minutes for automatic unlock, or click "Unlock Account" in the lockout email
- If you didn't trigger the lockout, change your password immediately after unlocking

LOST 2FA ACCESS:
Step 1: Use a backup recovery code (if available)
Step 2: If no backup codes: Visit www.techcorp-global.com/account-recovery
Step 3: Verify your identity with:
   - Government-issued photo ID
   - Last 4 digits of payment method on file
   - Answer to security questions
Step 4: Identity verification takes 24-48 hours
Step 5: 2FA will be temporarily disabled, allowing you to sign in and reconfigure

14. ACCOUNT DELETION
-----------------------
To permanently delete your TechCorp account:

Step 1: Back up any data you wish to keep (cloud data will be deleted)
Step 2: Cancel all active subscriptions
Step 3: Go to Account Settings > Privacy > Delete Account
Step 4: Enter your password and confirm
Step 5: A 30-day grace period begins during which you can reactivate
Step 6: After 30 days, all data is permanently and irreversibly deleted

WHAT IS DELETED:
- All personal information
- Order history
- Cloud storage data
- Device registrations
- Payment methods
- Support ticket history
- Reviews and forum posts

WHAT IS RETAINED (for legal compliance):
- Transaction records (up to 7 years per tax regulations)
- Warranty claims data (for the duration of active warranties)

15. PRIVACY AND DATA MANAGEMENT
-----------------------------------
TechCorp is committed to protecting your privacy. Manage your data at Account Settings > Privacy.

DATA ACCESS:
- Download your data: Request a complete copy of all data TechCorp has about you (delivered within 7 days)
- Data portability: Export data in standard formats (JSON, CSV)

DATA CONTROL:
- Ad personalization: Opt out of personalized advertising
- Analytics sharing: Control whether anonymized usage data is shared
- Location history: View and delete location data
- Search history: View and delete product search history
- Browsing data: Manage cookies and tracking preferences

GDPR/CCPA RIGHTS:
- Right to access: Know what data we collect
- Right to rectification: Correct inaccurate data
- Right to erasure: Delete your data (see Account Deletion)
- Right to portability: Export your data
- Right to object: Object to specific data processing activities
- Right to restrict: Limit how your data is processed

Submit privacy requests at privacy@techcorp-global.com or Account Settings > Privacy > Submit Request.

16. CONTACT INFORMATION
-------------------------
Account Support Phone: 1-800-TECH-ACCT (1-800-832-4228)
Email: accounts@techcorp-global.com
Security Team: security@techcorp-global.com
Privacy Team: privacy@techcorp-global.com
Enterprise Sales: enterprise-sales@techcorp-global.com
Live Chat: Available on www.techcorp-global.com (24/7)
""",

    # -----------------------------------------------------------------------
    # 8. FAQ SUPPORT GUIDE
    # -----------------------------------------------------------------------
    "faq_support_guide.txt": """
TECHCORP GLOBAL — FREQUENTLY ASKED QUESTIONS (FAQ)
=====================================================
Document Version: 6.1 | Effective Date: January 1, 2026 | Department: Customer Service

TABLE OF CONTENTS
-----------------
1. General Questions
2. Ordering and Payment
3. Shipping and Delivery
4. Returns and Refunds
5. Warranty and Repairs
6. Product Questions
7. Account Questions
8. Subscription and Billing
9. Technical Support
10. Enterprise and Business

1. GENERAL QUESTIONS
----------------------

Q: What is TechCorp Global?
A: TechCorp Global is a leading technology company that designs, manufactures, and sells premium consumer electronics including smartphones, laptops, tablets, smart home devices, and professional equipment. Founded in 2010, we serve over 50 million customers worldwide across 120+ countries.

Q: Where is TechCorp Global headquartered?
A: Our headquarters is located at 500 Innovation Drive, Suite 200, San Francisco, CA 94105, USA. We have regional offices in London (UK), Tokyo (Japan), Berlin (Germany), and Sydney (Australia).

Q: How do I contact TechCorp Global customer support?
A: You can reach us through multiple channels:
- Phone: 1-800-TECH-CORP (1-800-832-4267), available Mon-Fri 8AM-8PM EST, Sat 9AM-5PM EST
- Email: support@techcorp-global.com (response within 24 hours)
- Live Chat: www.techcorp-global.com (available 24/7)
- Social Media: @TechCorpSupport on Twitter/X, Facebook, and Instagram
- Community Forums: community.techcorp-global.com
- In-Store: Visit any TechCorp Global retail location

Q: Does TechCorp have physical retail stores?
A: Yes, TechCorp Global operates over 200 retail stores across North America, Europe, and Asia-Pacific. Find your nearest store at www.techcorp-global.com/stores.

Q: What are TechCorp Global's business hours?
A: Online store: Open 24/7. Customer support: Mon-Fri 8AM-8PM EST, Sat 9AM-5PM EST. Retail stores: Hours vary by location, typically Mon-Sat 10AM-9PM, Sun 11AM-6PM.

2. ORDERING AND PAYMENT
--------------------------

Q: How do I place an order?
A: Visit www.techcorp-global.com, add items to your cart, proceed to checkout, enter shipping and payment information, and confirm your order. You'll receive an order confirmation email within minutes.

Q: What payment methods do you accept?
A: We accept Visa, Mastercard, American Express, Discover, PayPal, TechCorp Store Credit, Gift Cards, Apple Pay, Google Pay, bank transfer (ACH), and cryptocurrency (Bitcoin, Ethereum) via BitPay. Enterprise customers can also use invoice billing.

Q: Can I modify or cancel my order after placing it?
A: Orders can be modified or cancelled within 1 hour of placement if they haven't entered the fulfillment process. After 1 hour or once processing begins, modifications are not possible. Contact customer support immediately for assistance.

Q: Do you offer financing or installment plans?
A: Yes! TechCorp PayFlex allows you to split purchases over 6, 12, or 24 months with 0% APR for qualified customers. Apply at checkout. Credit check required. Available for orders over $200.

Q: Is my payment information secure?
A: Absolutely. We use AES-256 encryption, tokenize all card data, and are PCI DSS Level 1 compliant. We also support 3D Secure 2.0 for additional authentication on online transactions.

Q: Do you offer student or educational discounts?
A: Yes, verified students and educators receive up to 15% off select products. Verify your status at www.techcorp-global.com/education. Military personnel and first responders also receive special pricing.

Q: How do I use a promo code or gift card?
A: Enter your promo code or gift card number in the "Promo Code" field at checkout. Only one promo code can be applied per order. Multiple gift cards can be used on a single order.

3. SHIPPING AND DELIVERY
---------------------------

Q: How long does shipping take?
A: Standard shipping: 5-7 business days. Expedited: 2-3 business days. Overnight: 1 business day. Same-day: Available in select metro areas for orders placed before 10 AM local time. Economy: 7-12 business days.

Q: Is free shipping available?
A: Yes, free standard shipping is available on all domestic orders over $50. TechCorp Premium members receive free expedited shipping, and Premium Plus members receive free overnight shipping on all orders.

Q: Do you ship internationally?
A: Yes, we ship to over 120 countries. International shipping rates and delivery times are calculated at checkout. Standard international shipping takes 10-21 business days, expedited 5-10 business days.

Q: How do I track my order?
A: Log in to your TechCorp account, go to Order History, and click Track Shipment. You'll also receive tracking information via email when your order ships. SMS tracking is available if enabled in your account settings.

Q: What if my package is lost or damaged?
A: Contact Customer Service within 30 days for lost packages or 48 hours for damaged packages. We'll initiate a carrier investigation and provide a replacement or refund once the investigation is complete.

Q: Can I change my shipping address after ordering?
A: Address changes are possible within 1 hour of ordering and before the order enters fulfillment. After shipping, a redirect fee of $10 may apply. Contact customer support for assistance.

4. RETURNS AND REFUNDS
-------------------------

Q: What is your return policy?
A: Physical products can be returned within 30 days of purchase (60 days for Premium members). Products must be in original packaging, unused, and in resalable condition. Digital products have a 14-day return window.

Q: How do I initiate a return?
A: Log in to your account, go to Order History, select the order, click Request Refund, and follow the instructions. You'll receive a prepaid return shipping label via email.

Q: How long does a refund take?
A: After we receive and inspect the return, refunds are processed within 5-10 business days for credit/debit cards, 3-5 business days for PayPal, and immediately for store credit.

Q: Can I exchange a product instead of returning it?
A: Yes, exchanges are available for a different size, color, or comparable model. Initiate an exchange through your account or contact customer support. If the exchange item costs more, you'll pay the difference.

Q: What items cannot be returned?
A: Customized/personalized products, activated software licenses, consumed digital content, gift cards, final-sale items, opened consumables, and completed services are non-refundable.

Q: What if I received a defective or damaged product?
A: Contact us within 48 hours of delivery. We'll provide a prepaid return label and offer a full refund or immediate replacement at no additional cost, regardless of standard return windows.

5. WARRANTY AND REPAIRS
--------------------------

Q: What warranty coverage comes with my product?
A: All TechCorp products come with a standard manufacturer's warranty: Smartphones 1 year, Laptops 2 years, Accessories 6 months, Enterprise equipment 3 years. See our full Warranty Policy for details.

Q: How do I file a warranty claim?
A: Contact TechCorp Support with your serial number and proof of purchase. Our team will troubleshoot the issue, and if covered under warranty, provide repair or replacement instructions including a prepaid shipping label.

Q: Do you offer extended warranties?
A: Yes, TechCare plans extend your warranty by 1-3 years with additional benefits including accidental damage coverage, priority support, and expedited repairs. Plans start at $49.99.

Q: How long do warranty repairs take?
A: Standard: 10-14 business days. TechCare Plus: 5-7 business days. TechCare Premium: 3-5 business days. Enterprise with on-site service: 4-24 hours.

Q: Can I transfer my warranty to a new owner?
A: Standard warranties can be transferred for a $25 fee. The original owner must initiate the transfer from their account. Extended warranty plans (TechCare) are non-transferable.

6. PRODUCT QUESTIONS
-----------------------

Q: Which smartphone should I choose?
A: TechCorp offers multiple smartphone tiers:
- Nova X1 (Flagship): Best camera, highest performance, premium build — $999-$1,499
- Nova S5 (Mid-range): Excellent value, great camera, solid performance — $499-$699
- Nova E3 (Budget): Affordable, reliable, essential features — $249-$349

Q: Are TechCorp products compatible with other brands' accessories?
A: TechCorp devices use standard USB-C for charging and data. They're compatible with Qi2 wireless chargers, standard Bluetooth accessories, and WiFi routers. Some proprietary features (like MagSafe 4 on laptops) require TechCorp-certified accessories.

Q: How often does TechCorp release new products?
A: Major product refreshes occur annually, typically in September (smartphones) and October (laptops). Mid-cycle updates and new accessory launches happen throughout the year.

Q: Where can I find product specifications?
A: Detailed specifications are available on each product page at www.techcorp-global.com. Product manuals are available for download at www.techcorp-global.com/manuals.

7. ACCOUNT QUESTIONS
-----------------------

Q: How do I create a TechCorp account?
A: Visit www.techcorp-global.com/create-account or sign up from any TechCorp device. You need an email address, and registration is free.

Q: I forgot my password. How do I reset it?
A: Go to www.techcorp-global.com/reset-password, enter your email, and follow the instructions. You can reset via email link, SMS code, or security questions.

Q: How do I enable two-factor authentication?
A: Go to Account Settings > Security > Two-Factor Authentication. Choose SMS, authentication app, or hardware key. We strongly recommend enabling 2FA for account security.

Q: How do I delete my TechCorp account?
A: Go to Account Settings > Privacy > Delete Account. There's a 30-day grace period during which you can reactivate. After 30 days, all data is permanently deleted.

Q: Can I merge multiple TechCorp accounts?
A: Account merging is available by contacting customer support. One account must be designated as primary. Purchase history and registered devices from both accounts will be consolidated.

8. SUBSCRIPTION AND BILLING
------------------------------

Q: What subscriptions does TechCorp offer?
A: TechCorp Premium ($9.99/mo), Premium Plus ($19.99/mo), Cloud Storage (starting at $0.99/mo), TechCare warranty plans, and various software subscriptions.

Q: How do I cancel a subscription?
A: Go to Account Settings > Subscriptions > [Subscription Name] > Cancel. Benefits continue until the end of the current billing period. No partial refunds for mid-cycle cancellations.

Q: Can I change my subscription plan?
A: Yes, you can upgrade or downgrade at any time. Upgrades take effect immediately with prorated billing. Downgrades take effect at the next billing cycle.

Q: My payment failed for a subscription. What happens?
A: We'll retry the payment 3 times over 7 days. You'll receive email notifications for each attempt. If all attempts fail, the subscription is suspended. Update your payment method within 30 days to reactivate without losing data.

Q: Do subscriptions auto-renew?
A: Yes, all subscriptions auto-renew unless cancelled. You'll receive a reminder email 7 days before each renewal. Annual subscriptions also send a reminder 30 days before renewal.

9. TECHNICAL SUPPORT
-----------------------

Q: How do I get technical support for my device?
A: Visit www.techcorp-global.com/support, call 1-800-TECH-CORP, use live chat, or visit a retail store. For guided troubleshooting, try our AI support assistant or refer to the Troubleshooting Guide.

Q: Can I get remote support?
A: Yes, TechCorp offers secure remote support sessions where a technician can view your screen and provide guided assistance. Available Monday-Friday 8AM-10PM EST, Saturday-Sunday 9AM-6PM EST.

Q: Where can I download software updates?
A: Updates are delivered over-the-air (OTA) on all devices. Check for updates in Settings > System > Software Update. Alternatively, download from www.techcorp-global.com/updates.

Q: My device is out of warranty. Can I still get it repaired?
A: Yes, out-of-warranty repairs are available at TechCorp service centers and authorized repair partners. Repair costs vary by device and issue. Get an estimate at www.techcorp-global.com/repair.

10. ENTERPRISE AND BUSINESS
------------------------------

Q: Does TechCorp offer enterprise solutions?
A: Yes, TechCorp Enterprise provides volume purchasing, custom configurations, dedicated support, MDM integration, fleet management, and customizable warranty programs.

Q: How do I set up an enterprise account?
A: Contact enterprise-sales@techcorp-global.com or call 1-800-TECH-BIZ (1-800-832-4249). Our enterprise team will assess your needs and set up a customized account.

Q: Do you offer volume discounts?
A: Yes, volume pricing is available for orders of 10+ units. Enterprise customers receive customized pricing based on volume, product mix, and contract terms.

Q: Is TechCorp compliant with enterprise security standards?
A: Yes, TechCorp is SOC 2 Type II certified, ISO 27001 certified, GDPR compliant, HIPAA compliant (for healthcare customers), and FedRAMP authorized (for government customers).

Q: Do you provide employee purchase programs?
A: Yes, enterprise clients can set up an Employee Purchase Program (EPP) that offers 10-20% discounts to employees. Contact your TechCorp account manager for details.
""",

    # -----------------------------------------------------------------------
    # 9. ENTERPRISE SUPPORT POLICY
    # -----------------------------------------------------------------------
    "enterprise_support_policy.txt": """
TECHCORP GLOBAL — ENTERPRISE SUPPORT POLICY
==============================================
Document Version: 4.0 | Effective Date: January 1, 2026 | Department: Enterprise Services

TABLE OF CONTENTS
-----------------
1. Overview
2. Support Tiers
3. Service Level Agreements (SLAs)
4. Support Channels
5. Incident Management
6. Escalation Procedures
7. Proactive Support Services
8. On-Site Support
9. Dedicated Account Management
10. Training and Enablement
11. Compliance and Security
12. Contact Information

1. OVERVIEW
-----------
TechCorp Global Enterprise Support provides comprehensive, mission-critical support services designed for organizations that depend on TechCorp technology for their daily operations. Our enterprise support programs are tailored to meet the unique needs of businesses of all sizes, from small businesses with 10 devices to multinational corporations with tens of thousands of deployed units.

This policy outlines the support services, response commitments, and escalation procedures available to TechCorp enterprise customers. Enterprise support is available as an add-on to any enterprise purchase agreement.

2. SUPPORT TIERS
------------------

TIER 1: BUSINESS ESSENTIALS (included with enterprise purchases)
- Business hours support: Monday-Friday, 8AM-6PM local time
- Email and phone support
- 8-hour response time for critical issues
- 24-hour response time for non-critical issues
- Access to enterprise knowledge base
- Quarterly business review

TIER 2: BUSINESS PROFESSIONAL ($15/device/month)
- Extended hours support: Monday-Friday, 7AM-10PM local time; Saturday 8AM-5PM
- Email, phone, and chat support
- 4-hour response time for critical issues
- 8-hour response time for non-critical issues
- Dedicated support queue (skip general queue)
- Dedicated account manager
- Monthly business review
- Proactive monitoring for critical systems

TIER 3: BUSINESS PREMIUM ($30/device/month)
- 24/7/365 support
- All channels including dedicated hotline
- 1-hour response time for critical issues
- 4-hour response time for non-critical issues
- Named senior support engineers
- On-site support availability (4-hour response in metro areas)
- Hot-swap device replacement (next business day)
- Weekly check-in calls
- Proactive fleet health monitoring
- Custom integration support

TIER 4: MISSION CRITICAL ($50/device/month)
- 24/7/365 premium support
- 15-minute response time for critical issues
- 1-hour response time for non-critical issues
- Dedicated support team (3-5 named engineers)
- On-site support (2-hour response in metro areas, 4-hour nationwide)
- Hot-swap device replacement (same-day in metro areas)
- Proactive issue prevention with AI-powered monitoring
- Custom SLAs negotiable
- Executive escalation path
- Disaster recovery support

3. SERVICE LEVEL AGREEMENTS (SLAs)
-------------------------------------

SEVERITY LEVELS:
- Severity 1 (Critical): Complete system failure or major feature unavailable affecting entire organization. Business impact: Operations halted.
- Severity 2 (High): Major feature impaired with limited workaround available. Business impact: Significant degradation.
- Severity 3 (Medium): Minor feature impaired with workaround available. Business impact: Moderate inconvenience.
- Severity 4 (Low): General inquiry, feature request, or minor cosmetic issue. Business impact: Minimal.

RESPONSE TIME COMMITMENTS (by tier):

| Severity | Essentials | Professional | Premium | Mission Critical |
|----------|-----------|-------------|---------|-----------------|
| Sev 1    | 8 hours   | 4 hours     | 1 hour  | 15 minutes      |
| Sev 2    | 24 hours  | 8 hours     | 4 hours | 1 hour          |
| Sev 3    | 48 hours  | 24 hours    | 8 hours | 4 hours         |
| Sev 4    | 5 days    | 48 hours    | 24 hours| 8 hours         |

RESOLUTION TARGETS:
- Severity 1: Resolution or workaround within 4-24 hours depending on tier
- Severity 2: Resolution within 1-5 business days depending on tier
- Severity 3: Resolution within 5-15 business days depending on tier
- Severity 4: Resolution within 15-30 business days depending on tier

SLA CREDITS: If TechCorp fails to meet the committed response times, enterprise customers may be eligible for SLA credits:
- 10% monthly credit for 1 SLA breach per month
- 20% monthly credit for 2+ SLA breaches per month
- 50% monthly credit for 3+ Severity 1 SLA breaches in a quarter

4. SUPPORT CHANNELS
---------------------

PHONE SUPPORT:
- Enterprise Support Line: 1-800-TECH-BIZ (1-800-832-4249)
- Mission Critical Hotline: Available to Tier 3 and 4 customers (dedicated number provided at onboarding)
- International: Regional numbers available for local-rate calling

EMAIL SUPPORT:
- General Enterprise: enterprise-support@techcorp-global.com
- Critical Issues: critical@techcorp-global.com
- Account Management: enterprise-accounts@techcorp-global.com

ONLINE PORTAL:
- Enterprise Support Portal: enterprise.techcorp-global.com/support
- Ticket submission, tracking, and history
- Fleet management dashboard
- Knowledge base and documentation
- Community forum for enterprise admins

API INTEGRATION:
- REST API for ticket management integration with ServiceNow, Jira, Zendesk
- Webhook support for real-time ticket status updates
- SSO integration for seamless portal access

5. INCIDENT MANAGEMENT
-------------------------

INCIDENT LIFECYCLE:
1. Detection: Issue identified by customer, monitoring system, or proactive scan
2. Reporting: Incident logged via support channel with severity classification
3. Triage: Support engineer reviews and confirms severity, assigns to appropriate team
4. Investigation: Root cause analysis begins, customer updated on progress
5. Resolution: Fix implemented and verified with customer
6. Closure: Incident closed after customer confirmation
7. Review: Post-incident review for Severity 1 and 2 incidents

INCIDENT COMMUNICATION:
- Severity 1: Updates every 30 minutes until resolution
- Severity 2: Updates every 2 hours during business hours
- Severity 3: Updates every 24 hours
- Severity 4: Updates at key milestones

POST-INCIDENT REPORTS:
For Severity 1 incidents, a detailed Root Cause Analysis (RCA) report is provided within 5 business days, including:
- Timeline of events
- Root cause identification
- Impact assessment
- Corrective actions taken
- Preventive measures implemented

6. ESCALATION PROCEDURES
---------------------------

AUTOMATIC ESCALATION:
- Severity 1 issues are automatically escalated to senior management after 2 hours without resolution
- Stale tickets (no update in 24+ hours) are automatically escalated

CUSTOMER-INITIATED ESCALATION:
Level 1: Support engineer → Team lead (call support and request escalation)
Level 2: Team lead → Support manager (email enterprise-escalation@techcorp-global.com)
Level 3: Support manager → Director of Enterprise Support (call escalation hotline)
Level 4: Director → VP of Customer Success (email vp-customersuccess@techcorp-global.com)

EXECUTIVE ESCALATION (Tier 4 only):
- Direct access to VP-level executives for critical business-impact issues
- Guaranteed response within 30 minutes
- Available 24/7 for Severity 1 incidents

7. PROACTIVE SUPPORT SERVICES
---------------------------------
Available for Professional tier and above:

FLEET HEALTH MONITORING:
- Real-time monitoring of device health metrics (battery, storage, performance)
- Automated alerts for devices approaching failure thresholds
- Monthly fleet health reports with recommendations
- Predictive failure detection using AI/ML models

SECURITY MONITORING:
- Vulnerability alerts specific to deployed TechCorp products
- Security patch deployment tracking
- Compliance status dashboard
- Threat intelligence briefings (Premium and Mission Critical tiers)

SOFTWARE MANAGEMENT:
- OS and firmware update scheduling and deployment
- Staged rollout support with rollback capabilities
- Compatibility testing for enterprise applications
- Pre-release testing access for upcoming updates

8. ON-SITE SUPPORT
--------------------
Available for Premium and Mission Critical tiers:

COVERAGE:
- Metro areas: 4-hour response (Premium), 2-hour response (Mission Critical)
- Non-metro areas: Next business day (Premium), 4-hour response (Mission Critical)
- International: Response times vary by location (consult with account manager)

ON-SITE SERVICES:
- Hardware repair and replacement
- Device setup and migration assistance
- Network troubleshooting
- Training delivery at customer site
- Health check and preventive maintenance

SCHEDULING:
- On-demand for urgent issues
- Scheduled visits for planned maintenance and deployments
- Regular on-site presence available for Mission Critical customers (weekly or monthly)

9. DEDICATED ACCOUNT MANAGEMENT
-----------------------------------
Available for Professional tier and above:

YOUR ACCOUNT MANAGER PROVIDES:
- Single point of contact for all TechCorp matters
- Quarterly (Professional) or monthly (Premium/Mission Critical) business reviews
- Product roadmap briefings
- Renewal and upgrade recommendations
- Issue tracking and resolution oversight
- Budget planning assistance
- Custom solutions consultation

TECHNICAL ACCOUNT MANAGER (Mission Critical only):
- Deep technical expertise on TechCorp products
- Architecture and deployment planning
- Custom integration development support
- Performance optimization consulting
- Disaster recovery planning

10. TRAINING AND ENABLEMENT
------------------------------

AVAILABLE TRAINING:
- Admin training: Device management, MDM configuration, security policies
- End-user training: Device orientation, productivity features, best practices
- IT staff training: Advanced troubleshooting, deployment planning, integration

DELIVERY METHODS:
- Online (self-paced): Access via enterprise.techcorp-global.com/training
- Live virtual: Instructor-led webinars (included for Professional+)
- On-site: Instructor-led training at customer location (Premium and Mission Critical)
- Custom curriculum: Tailored training programs for specific organizational needs

CERTIFICATION:
- TechCorp Certified Administrator (TCA)
- TechCorp Certified Deployment Specialist (TCDS)
- Certifications valid for 2 years with renewal options

11. COMPLIANCE AND SECURITY
------------------------------
TechCorp Enterprise Support maintains the following compliance certifications:

- SOC 2 Type II (annual audit)
- ISO 27001:2022
- GDPR (EU data protection)
- HIPAA (healthcare data, available with BAA)
- FedRAMP Moderate (US government)
- PCI DSS Level 1 (payment data)
- CCPA (California consumer privacy)

DATA HANDLING:
- All support interactions are logged and encrypted
- Customer data accessed during support is handled per DPA (Data Processing Agreement)
- Support engineers are background-checked and undergo annual security training
- Data residency options available (US, EU, APAC)

12. CONTACT INFORMATION
-------------------------
Enterprise Support: 1-800-TECH-BIZ (1-800-832-4249)
Critical Issues: critical@techcorp-global.com
Enterprise Portal: enterprise.techcorp-global.com
Account Management: enterprise-accounts@techcorp-global.com
Enterprise Sales: enterprise-sales@techcorp-global.com
Training: enterprise-training@techcorp-global.com
""",

    # -----------------------------------------------------------------------
    # 10. SUBSCRIPTION & BILLING POLICY
    # -----------------------------------------------------------------------
    "subscription_billing_policy.txt": """
TECHCORP GLOBAL — SUBSCRIPTION AND BILLING POLICY
=====================================================
Document Version: 3.5 | Effective Date: January 1, 2026 | Department: Finance

TABLE OF CONTENTS
-----------------
1. Overview
2. Available Subscriptions
3. Subscription Enrollment
4. Billing Cycle and Payment
5. Price Changes
6. Upgrading and Downgrading
7. Subscription Cancellation
8. Refund Policy for Subscriptions
9. Free Trials
10. Family and Shared Subscriptions
11. Enterprise Subscriptions
12. Payment Failures and Suspension
13. Taxes and Fees
14. Promotional Pricing
15. Contact Information

1. OVERVIEW
-----------
TechCorp Global offers a range of subscription services designed to enhance your TechCorp experience. This policy outlines the terms, billing procedures, and management options for all TechCorp subscription products.

By subscribing to any TechCorp service, you agree to the terms outlined in this policy as well as the TechCorp Global Terms of Service. Subscriptions are recurring charges billed automatically to your selected payment method unless cancelled.

2. AVAILABLE SUBSCRIPTIONS
-----------------------------

a) TECHCORP CLOUD STORAGE
   - Free: 5GB (included with account)
   - Basic: 50GB — $0.99/month or $9.99/year
   - Standard: 200GB — $2.99/month or $29.99/year
   - Premium: 2TB — $9.99/month or $99.99/year
   - Family: 2TB shared (up to 6 members) — $14.99/month or $149.99/year

b) TECHCORP PREMIUM MEMBERSHIP
   - Premium: $9.99/month or $99/year
   - Premium Plus: $19.99/month or $199/year

c) TECHCARE WARRANTY PLANS
   - TechCare Basic: $49.99 - $99.99 (one-time payment per device)
   - TechCare Plus: $99.99 - $199.99 (one-time payment per device)
   - TechCare Premium: $199.99 - $399.99 (one-time payment per device)

d) TECHCORP SOFTWARE SUBSCRIPTIONS
   - TechOffice Suite: $6.99/month or $69.99/year
   - TechCreative Suite: $14.99/month or $149.99/year
   - TechDev Professional: $9.99/month or $99.99/year
   - TechSecurity+: $4.99/month or $49.99/year

e) ENTERPRISE SUBSCRIPTIONS
   - Enterprise MDM: Custom pricing
   - Enterprise Support Tiers: $15-$50/device/month (see Enterprise Support Policy)
   - Enterprise Cloud: Custom storage at volume pricing

3. SUBSCRIPTION ENROLLMENT
-----------------------------
To subscribe to a TechCorp service:

Step 1: Log in to your TechCorp account at www.techcorp-global.com
Step 2: Navigate to the subscription you want (Settings > Subscriptions or the specific product page)
Step 3: Select your plan (monthly or annual)
Step 4: Enter or confirm your payment method
Step 5: Review the terms and confirm your subscription
Step 6: You'll receive a confirmation email with subscription details

BUNDLED SUBSCRIPTIONS:
- TechCorp One ($24.99/month): Includes Premium membership + TechOffice Suite + 200GB Cloud
- TechCorp One Pro ($39.99/month): Includes Premium Plus + TechCreative Suite + 2TB Cloud + TechSecurity+
- Bundles offer 20-35% savings compared to individual subscriptions

4. BILLING CYCLE AND PAYMENT
-------------------------------

BILLING DATES:
- Monthly subscriptions: Billed on the same date each month (e.g., subscribed on March 15, billed on the 15th of each month)
- Annual subscriptions: Billed on the anniversary date of enrollment
- If the billing date doesn't exist in a month (e.g., 31st), billing occurs on the last day of that month

PAYMENT METHODS:
- Credit cards (Visa, Mastercard, American Express, Discover)
- Debit cards
- PayPal
- Bank account (ACH)
- TechCorp Store Credit (auto-applied before other payment methods)
- Apple Pay / Google Pay (on compatible devices)

BILLING NOTIFICATIONS:
- 7 days before renewal: Upcoming renewal reminder email
- 30 days before annual renewal: Early reminder with option to cancel or change plan
- Day of billing: Payment confirmation or failure notification
- Receipts available in Account Settings > Subscriptions > Billing History

5. PRICE CHANGES
-------------------
TechCorp reserves the right to adjust subscription prices. When price changes occur:

- Existing subscribers will be notified at least 30 days before the change takes effect
- Annual subscribers are protected at their current rate until their next renewal date
- Monthly subscribers may see the new price at the next billing cycle after the 30-day notice period
- Subscribers always have the option to cancel before a price increase takes effect
- Price decreases are applied automatically at the next billing cycle
- Grandfathered rates may be available for long-term subscribers (3+ years) at TechCorp's discretion

6. UPGRADING AND DOWNGRADING
-------------------------------

UPGRADING:
- Upgrades take effect immediately
- Prorated billing: You pay the difference for the remaining days in your current billing cycle
- Annual-to-annual upgrades are prorated based on remaining months
- All features of the new plan are available immediately

DOWNGRADING:
- Downgrades take effect at the end of the current billing period
- You retain access to higher-tier features until the current period ends
- Data exceeding the new plan's limits (e.g., cloud storage) will not be deleted automatically
- You'll be notified to manage data exceeding the new plan's limits within 90 days
- After 90 days, data may be archived (retrievable for 1 year) and eventually deleted

SWITCHING BETWEEN MONTHLY AND ANNUAL:
- Monthly to annual: Effective immediately, prorated credit for remaining monthly period applied
- Annual to monthly: Takes effect at the end of the current annual period; no prorated refund for remaining annual period

7. SUBSCRIPTION CANCELLATION
-------------------------------
To cancel a subscription:

Step 1: Go to Account Settings > Subscriptions
Step 2: Select the subscription you want to cancel
Step 3: Click "Cancel Subscription"
Step 4: Select your reason for cancellation (optional but appreciated)
Step 5: Confirm cancellation

CANCELLATION TERMS:
- Cancellation takes effect at the end of the current billing period
- You retain access to subscription benefits until the period ends
- No partial refunds for unused portions of the billing period (exceptions apply — see Refund Policy for Subscriptions)
- Cancelled subscriptions can be reactivated within 30 days without losing data or settings
- After 30 days, data associated with the subscription may begin the archival process
- After 90 days, archived data may be permanently deleted

8. REFUND POLICY FOR SUBSCRIPTIONS
--------------------------------------
Monthly Subscriptions:
- Refund available within 48 hours of charge if no subscription features were used during that billing cycle
- No refund after 48 hours or after using subscription features

Annual Subscriptions:
- Full refund within 14 days of initial purchase or renewal if subscription features haven't been used
- Prorated refund within 30 days of initial purchase based on unused months
- No refund after 30 days from initial purchase or renewal date
- Exception: If TechCorp discontinues a service, affected subscribers will receive a prorated refund for the remaining period

First-Time Subscribers:
- Special 30-day satisfaction guarantee for first-time subscribers
- Full refund if cancelled within 30 days of initial subscription, regardless of usage
- This guarantee applies once per customer per subscription type

9. FREE TRIALS
-----------------
TechCorp offers free trials for select subscription services:

AVAILABLE TRIALS:
- TechCorp Premium: 7-day free trial
- TechCorp Cloud Premium: 30-day free trial
- TechOffice Suite: 14-day free trial
- TechCreative Suite: 14-day free trial
- TechCorp One Bundle: 7-day free trial

TRIAL TERMS:
- One free trial per customer per service (determined by account and payment method)
- Payment method required to start a trial (not charged during trial period)
- Full access to all features during the trial period
- Automatic conversion to paid subscription at trial end unless cancelled
- Cancellation available at any time during the trial at no charge
- Reminder email sent 2 days before trial expires

10. FAMILY AND SHARED SUBSCRIPTIONS
---------------------------------------
Select subscriptions support family sharing:

SHAREABLE SUBSCRIPTIONS:
- TechCorp Cloud Family Plan (dedicated family plan required)
- TechCorp Premium and Premium Plus (shared with up to 5 family members)
- TechOffice Suite Family (up to 6 users)
- TechCorp One Bundle (shared with up to 5 family members)

FAMILY SHARING RULES:
- The subscription owner (organizer) is responsible for payment
- Each family member has their own private account and storage space
- The organizer can manage family members and permissions
- Family members must be in the same country/region
- Children under 13 require parental consent (under 16 in EU)
- Removing a family member revokes their access immediately
- If the organizer cancels, all family members lose access at the end of the billing period

11. ENTERPRISE SUBSCRIPTIONS
-------------------------------
Enterprise subscriptions have specific terms:

BILLING OPTIONS:
- Monthly per-device billing
- Annual contract with monthly payments
- Annual contract with upfront payment (5% discount)
- Multi-year contracts available (10-20% discount)
- Custom billing schedules for large deployments

ENTERPRISE-SPECIFIC TERMS:
- Minimum 10-device commitment for enterprise pricing
- Volume discounts applied automatically:
  * 10-99 devices: Standard enterprise pricing
  * 100-499 devices: 10% volume discount
  * 500-999 devices: 15% volume discount
  * 1,000+ devices: 20% volume discount (custom pricing available)
- Net 30 payment terms (Net 60 available for qualifying organizations)
- Dedicated invoice portal at enterprise.techcorp-global.com/billing
- Purchase order (PO) and procurement system integration available

CONTRACT RENEWAL:
- Auto-renewal with 60-day advance notice
- Rate lock guaranteed for the duration of multi-year contracts
- Renewal negotiations available 90 days before contract expiration
- Grace period of 30 days after contract expiration for renewal without service interruption

12. PAYMENT FAILURES AND SUSPENSION
---------------------------------------
If a subscription payment fails:

DAY 1: Payment failure notification sent via email
DAY 3: Second payment attempt made automatically; reminder email sent
DAY 7: Third payment attempt; in-app notification; limited feature access warning
DAY 10: Subscription suspended; most features disabled; data preserved
DAY 30: Final notice; update payment method to reactivate
DAY 60: Subscription cancelled; data archival begins
DAY 90: Archived data eligible for permanent deletion

TO REACTIVATE:
- During suspension (days 10-30): Update payment method; subscription reactivated automatically
- After cancellation (days 30-60): Resubscribe; data restored from archive
- After 60 days: Resubscribe; data may have been deleted

IMPORTANT: To avoid service interruption, keep your payment method up to date. Add a backup payment method at Account Settings > Payment Methods > Add Backup.

13. TAXES AND FEES
--------------------
Subscription prices are listed exclusive of applicable taxes. The following taxes may apply:

- US state sales tax (varies by state, 0-10.25%)
- EU VAT (varies by country, 17-27%)
- UK VAT (20%)
- Canadian GST/HST/PST (varies by province)
- Australian GST (10%)
- Other applicable local taxes

TAX-EXEMPT ORGANIZATIONS:
- Upload tax-exempt certificate at Account Settings > Payment > Tax Exemption
- Exemption applies to future billing; retroactive adjustment available for the current billing period
- Annual certificate renewal required

14. PROMOTIONAL PRICING
--------------------------
TechCorp periodically offers promotional pricing on subscriptions:

COMMON PROMOTIONS:
- New subscriber discounts (up to 50% off first 3 months)
- Annual plan discounts (typically save 15-20% vs. monthly)
- Bundle discounts (save 20-35% with TechCorp One bundles)
- Student discounts (up to 40% off select subscriptions; requires verification)
- Black Friday / Cyber Monday deals (up to 60% off annual plans)
- Loyalty discounts for existing subscribers (offered at renewal)

PROMOTIONAL TERMS:
- Promotional rates apply for the specified duration only
- After the promotional period, standard pricing applies
- Promotional pricing cannot be combined with other offers unless stated
- TechCorp reserves the right to modify or end promotions at any time
- Existing subscribers may request price matching for public promotions within 14 days

15. CONTACT INFORMATION
-------------------------
Billing Support Phone: 1-800-TECH-BILL (1-800-832-4245)
Email: billing@techcorp-global.com
Enterprise Billing: enterprise-billing@techcorp-global.com
Billing Portal: www.techcorp-global.com/billing
Subscription Management: Account Settings > Subscriptions
""",
}


def generate_documents(output_dir: str) -> None:
    """
    Write all synthetic enterprise documents to the specified directory.

    Args:
        output_dir: Path to the directory where documents will be created.
    """
    os.makedirs(output_dir, exist_ok=True)

    for filename, content in DOCUMENTS.items():
        filepath = os.path.join(output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content.strip())
        print(f"[+] Generated: {filepath}")

    print(f"\n✅ Successfully generated {len(DOCUMENTS)} enterprise documents in {output_dir}")


if __name__ == "__main__":
    # Default output to data/documents relative to package root
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    default_output = os.path.join(base_dir, "data", "documents")

    output = sys.argv[1] if len(sys.argv) > 1 else default_output
    generate_documents(output)
