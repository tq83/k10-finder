import json

results = {
  "runDate": "2026-12-18",
  "runTimeAZ": "2026-12-18T08:23:00-07:00",
  "batRefresh": [
    {
      "id": "k10-332",
      "url": "https://bringatrailer.com/listing/1987-chevrolet-c-k-v10-pickup-44/",
      "title": "1987 Chevrolet V10 Silverado 4x4 4-Speed",
      "lot": "279,708",
      "status": "active",
      "currentBid": 22500,
      "bidCount": 4,
      "priceType": "bid",
      "reserve": True,
      "auctionEnd": "2026-12-18T13:59:00-07:00",
      "note": "Up from $20,255 to $22,500 (4 bids, high bidder JSAE at 9:32 AM ET / 7:32 AM AZ). Ends TODAY Fri Dec 18 at 1:59 PM AZ."
    },
    {
      "id": "k10-333",
      "url": "https://bringatrailer.com/listing/1971-chevrolet-k20-pickup-9/",
      "title": "6.0L Vortec-Powered 1971 Chevrolet K20 Pickup 4x4",
      "lot": "279,611",
      "status": "active",
      "currentBid": 31000,
      "bidCount": 17,
      "priceType": "bid",
      "reserve": True,
      "auctionEnd": "2026-12-18T11:42:00-07:00",
      "note": "Up from $22,000 to $31,000 (17 bids, high bidder jeffcar on Dec 17). Ends TODAY Fri Dec 18 at 11:42 AM AZ. Now slightly above the ~$20-30k fair range."
    },
    {
      "id": "k10-349",
      "url": "https://bringatrailer.com/listing/1984-chevrolet-k10-pickup-25/",
      "title": "No Reserve: 350-Powered 1984 Chevrolet K10 Scottsdale 4x4",
      "lot": "279,899",
      "status": "active",
      "currentBid": 10000,
      "bidCount": 9,
      "priceType": "bid",
      "reserve": False,
      "auctionEnd": "2026-12-20T11:10:00-07:00",
      "note": "Up from $9,650 to $10,000 (9 bids, high bidder Sap5Ranch on Dec 17, No Reserve). Ends Sun Dec 20 at 11:10 AM AZ."
    }
  ],
  "newListings": [
    {
      "year": 1973,
      "make": "Chevrolet",
      "model": "K10",
      "trim": "4x4 (80's front clip swap, 454 V8)",
      "engine": "454ci V8 (slightly modified)",
      "transmission": "Fresh TH350 3-speed automatic, NP203 transfer case, 4WD",
      "price": 33000,
      "priceType": "ask",
      "auctionEnd": None,
      "mileage": None,
      "mileageNote": "5,000 shown on odometer (likely since build/gauges; Autometer gauges installed, total TMU)",
      "location": "Ramona, CA",
      "state": "CA",
      "lat": 33.042,
      "lng": -116.868,
      "source": "Craigslist (San Diego, by owner)",
      "url": "https://www.craigslist.org/view/d/ramona-1973-chevrolet-k10-4x4/vXNwGovb719Q7nEvUHY21t",
      "imageUrls": [
        "https://images.craigslist.org/00707_d5WfWWiyUMc_0CI0t2_600x450.jpg",
        "https://images.craigslist.org/00p0p_342IAwR2r3o_0CI0t2_600x450.jpg",
        "https://images.craigslist.org/00q0q_9VID9lvjAFf_0CI0t2_600x450.jpg",
        "https://images.craigslist.org/00f0f_aHXCk2DX5Ss_0CI0t2_600x450.jpg",
        "https://images.craigslist.org/00z0z_3GruEkgVHQf_0CI0t2_600x450.jpg",
        "https://images.craigslist.org/00x0x_gUCdlBLsI1P_0t20CI_600x450.jpg",
        "https://images.craigslist.org/00404_i4IuE3PH5u6_0t20CI_600x450.jpg",
        "https://images.craigslist.org/00101_83JEsFLsJrR_0t20CI_600x450.jpg",
        "https://images.craigslist.org/00o0o_7KcR1u1G2VD_0t20CI_600x450.jpg"
      ],
      "condition": ["454 V8", "A/C", "Fresh Paint", "New Suspension", "Autometer Gauges", "Smog Exempt (CA)"],
      "redFlags": [
        "Rebuilt title",
        "1980s front clip swapped onto 1973 body/frame (not period-correct)",
        "NP203 full-time transfer case",
        "Odometer 5,000 (TMU, aftermarket Autometer gauges)"
      ],
      "notes": "Posted ~8:00 AM AZ Dec 18 on San Diego Craigslist (Ramona, CA). 1973 K10 4x4 with 80s front clip, slightly modified 454 V8, fresh TH350, NP203, new paint/wheels/suspension/bumpers, Autometer gauges, RetroSound stereo, A/C. Smog-exempt in CA. Rebuilt title + mismatched front clip cap value well below $33k ask (~$20-25k fair).",
      "valueRating": "pricey"
    },
    {
      "year": 1985,
      "make": "Chevrolet",
      "model": "K10",
      "trim": "Short Bed 4x4 (lifted, 4-speed manual)",
      "engine": "5.7L (350ci) V8 4BBL w/ Hedman long-tube headers & dual exhaust",
      "transmission": "4-speed manual, 4WD",
      "price": 29495,
      "priceType": "ask",
      "auctionEnd": None,
      "mileage": None,
      "mileageNote": "1,662 shown (marked Unknown/TMU by dealer)",
      "location": "Lithia Springs, GA",
      "state": "GA",
      "lat": 33.783,
      "lng": -84.656,
      "source": "Streetside Classics (Atlanta, dealer)",
      "url": "https://www.streetsideclassics.com/vehicles/9578-atl/1985-chevrolet-k10-4x4",
      "imageUrls": [
        "https://cdn.dealeraccelerate.com/streetside/1/53791/5115148/790x1024/1985-chevrolet-k10-4x4"
      ],
      "condition": ["Short Bed", "4-Speed Manual", "Lifted", "Power Windows", "Front Disc Brakes", "New Arrival"],
      "redFlags": [
        "A/C listed as Non-Functional",
        "TMU mileage (1,662 shown, Unknown)",
        "No spare tire",
        "Coming Soon / full photo set and write-up pending"
      ],
      "notes": "Streetside Classics Atlanta Stock #9578-ATL (New Arrival / Coming Soon). Dark Gray Metallic over Black vinyl interior. Short-bed lifted 4x4 with 5.7L V8 4bbl, 4-speed manual, Hedman long-tube headers, dual exhaust, 18-inch wheels on 305/70R18 tires, power steering, power front disc brakes, tilt wheel, power windows. Price includes dealer doc fee. Fairly priced for a short-bed manual K10 once non-functional A/C (~$1.5-2.5k fix) is factored in.",
      "valueRating": "fair"
    },
    {
      "year": 1983,
      "make": "Chevrolet",
      "model": "C20 Scottsdale 4x4 Conversion",
      "trim": "Scottsdale 20 (born 2WD C20, converted to 4x4, 6.0L LS swap)",
      "engine": "6.0L Vortec / LS V8 w/ cold-air intake, long-tube headers, dual exhaust",
      "transmission": "TH400 3-speed automatic, floor-shifted 4WD",
      "price": 45995,
      "priceType": "ask",
      "auctionEnd": None,
      "mileage": None,
      "mileageNote": "26,768 shown (TMU)",
      "location": "Cheswick, PA",
      "state": "PA",
      "lat": 40.542,
      "lng": -79.798,
      "source": "Fourbie Exchange (MAXmotive, dealer)",
      "url": "https://www.fourbieexchange.com/listing/1983-chevrolet-c20-scottsdale-4x4-conversion",
      "imageUrls": [
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-1.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-2.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-3.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-4.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-5.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-6.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-7.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-8-2.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-9.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-10.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-11.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-12.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-13.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-14.webp",
        "https://www.fourbieexchange.com/storage/uploads/9291/1983-chevrolet-c20-scottsdale-4x4-conversion-15.webp"
      ],
      "condition": ["6.0L LS Swap", "A/C", "All-Spring Lift", "37-Inch Tires", "Spray-In Bedliner", "Clean Title"],
      "redFlags": [
        "Born 2WD C20 converted to 4x4 (not factory K-series)",
        "3/4-ton long bed (not half-ton K10)",
        "TH400 3-speed auto (no overdrive) on 37s",
        "TMU mileage (26,768 shown)",
        "Dealer fees may apply"
      ],
      "notes": "MAXmotive Stock #U1970 (Cheswick, PA), newly listed on Fourbie Exchange. Built in Flint, MI as a 2WD C20, converted to 4x4 with 8-lug 10-bolt front / 14-bolt semi-float rear, 6.0L Vortec LS V8, TH400, all-spring lift, 20-inch Fuel chrome wheels on 37-inch Mastercraft MXT tires, Red/Tan two-tone, A/C, clean title. Steep ask for a 2WD-born 3/4-ton conversion without overdrive.",
      "valueRating": "pricey"
    },
    {
      "year": 1987,
      "make": "Chevrolet",
      "model": "V10",
      "trim": "4x4 (LS1 swap, 4-inch lift, Metallic Brown)",
      "engine": "Fuel-injected LS1 V8 (factory VIN H = 305 TBI, swapped to LS1)",
      "transmission": "4L60E 4-speed automatic, NP205 transfer case, 4WD",
      "price": 50000,
      "priceType": "ask",
      "auctionEnd": None,
      "mileage": None,
      "mileageNote": "48 km shown (custom gauge cluster, likely since build; total TMU)",
      "location": "Saskatoon, SK, Canada (listed as Billings, MT)",
      "state": "MT",
      "lat": 45.783,
      "lng": -108.501,
      "source": "Hagerty Marketplace (private/dealer NorthC87)",
      "url": "https://www.hagerty.com/marketplace/classified/1987-Chevrolet-V10/68d80587-cd95-4077-8ffb-c1852e8a646e",
      "imageUrls": [
        "https://hagerty-hdc-production.imgix.net/69edf9f0-6b2e-4345-bdbd-28ca969b88ef.jpeg",
        "https://hagerty-hdc-production.imgix.net/f210db06-a249-4e02-8d83-f0e2e30835ec.jpeg",
        "https://hagerty-hdc-production.imgix.net/c7739136-156f-47c6-883b-c97a6bcbb3f1.jpeg",
        "https://hagerty-hdc-production.imgix.net/3000c90b-2f9c-4aef-83a8-f35114f90659.jpeg",
        "https://hagerty-hdc-production.imgix.net/97f86b07-f936-492c-825f-21b6f16d41c5.jpeg",
        "https://hagerty-hdc-production.imgix.net/ecea861a-c7e0-4a23-a77a-0c96a3ba012c.jpeg",
        "https://hagerty-hdc-production.imgix.net/fcc2da94-48d5-40d4-a717-f0e29b4451f0.jpeg",
        "https://hagerty-hdc-production.imgix.net/cb99d601-2bdc-45e8-899c-f49e1cc60d6c.jpeg",
        "https://hagerty-hdc-production.imgix.net/d5332ee7-3526-470a-9d03-5cdcb174d6a5.jpeg",
        "https://hagerty-hdc-production.imgix.net/314ef7dd-94c0-4f3b-b40f-4570b70ae2cb.jpeg",
        "https://hagerty-hdc-production.imgix.net/cae71c1e-8d71-492e-87e5-a41f3b693dfb.jpeg",
        "https://hagerty-hdc-production.imgix.net/04c288db-d421-4d52-84b0-a46914087258.jpeg",
        "https://hagerty-hdc-production.imgix.net/5dc7ca2d-ee5a-4a8e-ab64-f304e1cd5db7.jpeg",
        "https://hagerty-hdc-production.imgix.net/32d6a043-fcb9-4be8-99af-30e137eb49ed.jpeg",
        "https://hagerty-hdc-production.imgix.net/3b542d63-f02a-4650-92b2-f74e8b781a72.jpeg"
      ],
      "condition": ["LS1 V8 Swap", "4L60E Overdrive", "NP205 Transfer Case", "Dana 44 / 12-Bolt 3.73 Locker", "A/C", "4-Inch Lift", "35-Inch BFG A/Ts"],
      "redFlags": [
        "Truck is physically located in Saskatoon, Saskatchewan, Canada (listed as Billings, MT — requires US import/border logistics)",
        "Odometer in kilometers (48 km shown, TMU)",
        "Top of $50k budget"
      ],
      "notes": "VIN 1GCEV14H4HJ123321 (true 1987 V10 4x4, originally 305 TBI). Listed Dec 7 on Hagerty Marketplace by NorthC87. Upgraded with LS1 V8, 4L60E overdrive auto, NP205, Dana 44 front, 12-bolt rear w/ 3.73 gears & rear locker, 4-inch lift, 35-inch BFG A/Ts on bronze Black Rhino wheels, Metallic Brown w/ hand-painted pinstripe, custom brown interior, A/C. Strong spec list, though Canadian location adds import/shipping friction.",
      "valueRating": "fair"
    }
  ],
  "priceChangesAndDiscrepancies": [
    {
      "type": "price_drop",
      "trackedIds": ["k10-30", "k10-223"],
      "vehicle": "1985 Chevrolet K-10 Custom Deluxe ('Short Box Square Body', Grand Rapids, MI)",
      "oldPrice": 23900,
      "newPrice": 22900,
      "details": "GR Auto Gallery dropped direct price from $23,900 to $22,900 (ClassicCars.com dropped $24,110 -> $23,110)."
    },
    {
      "type": "davis_discrepancy_and_price_change",
      "stock": "78C9442",
      "vehicle": "1978 Chevrolet K10 Squarebody 4x4 COMING SOON!! (18,105 mi, Brown/Orange)",
      "davisAutoSalesPrice": "$78,500 (changed from Call For Price)",
      "davis4x4Price": "Please Call for Price",
      "url": "https://www.davisautosales.com/windowsticker/vehicle/1273066/1978_CHEVROLET_K10_SQUAREBODY_4X4",
      "note": "Over $50k budget; price discrepancy between davisautosales.com ($78,500) and davis4x4.com/custom-11 (Call for Price)."
    },
    {
      "type": "davis_discrepancy_and_price_change",
      "stock": "83C1087T 1",
      "vehicle": "1983 Chevrolet C/K 10 Stepside 4x4 COMING SOON!! (Burgundy/Black)",
      "davisAutoSalesPrice": "$85,000 (changed from Call For Price)",
      "davis4x4Price": "Please Call for Price",
      "url": "https://www.davisautosales.com/windowsticker/vehicle/1269084/1983_CHEVROLET_C/K_10",
      "note": "Over $50k budget; price discrepancy between davisautosales.com ($85,000) and davis4x4.com/custom-11 (Call for Price)."
    }
  ],
  "soldOrGoneTracked": [
    {
      "id": "k10-165",
      "alsoAffects": ["k10-220"],
      "vehicle": "1976 Chevrolet K10 Stepside 4x4 ($48,495, Streetside Classics Atlanta, Stock #9501-ATL)",
      "url": "https://www.streetsideclassics.com/vehicles/9501-atl/1976-chevrolet-k10-stepside-4x4",
      "status": "SOLD",
      "note": "Marked SOLD on Streetside Classics; k10-220 on Hemmings is the same Lithia Springs GA truck."
    },
    {
      "id": "k10-187",
      "vehicle": "1980 Chevrolet K20 ($26,900, Worldwide Vintage Autos, Stock #WWVA1958.JF)",
      "url": "https://www.worldwidevintageautos.com/vehicles/22406/1980-chevrolet-k20",
      "status": "SOLD",
      "note": "Explicitly marked 'Sold' on Worldwide Vintage Autos detail page and removed from active inventory list."
    },
    {
      "id": "k10-193",
      "vehicle": "1984 Chevrolet K10 ($29,900, Sparky's Machines)",
      "url": "https://sparkysmachines.com/our-cars/1984-chevrolet-k10/",
      "status": "WATCH_UNLISTED_ON_INDEX",
      "note": "No longer listed on sparkysmachines.com/our-cars/ index, though direct URL still loads at $29,900 without a SOLD tag. Recommend verifying before removing."
    }
  ],
  "notableOutOfBudget": [
    {
      "vehicle": "1977 Chevy K20 ($17,500, Los Angeles / Beverly Hills, CA — Craigslist)",
      "url": "https://www.craigslist.org/view/d/los-angeles-1977-chevy-k20/d4DYv2uugQReK1WSoq4TKr",
      "note": "Under $20k ($17,500). Original paint, 32,648 miles claimed, passed CA smog, clean CA title, camper shell included. Posted 16 days ago."
    },
    {
      "vehicle": "1969 Chevrolet K10 Conversion by Velocity Restorations ($110,000 bid — BaT)",
      "url": "https://bringatrailer.com/listing/1969-chevrolet-c10-pickup-228/",
      "note": "Over $50k; ends Dec 24 at 12:02 PM AZ."
    },
    {
      "vehicle": "1984 Chevrolet K10 ($95,000 — Hagerty Marketplace, MaxximumMotors.com, Ocala FL)",
      "url": "https://www.hagerty.com/marketplace/classified/1984-Chevrolet-K10/79fd4f5c-b569-4e5d-9aa0-52d77c5a1696",
      "note": "Over $50k."
    },
    {
      "vehicle": "1972 Chevrolet K20 ($125,000 — Hagerty Marketplace, MaxximumMotors.com, Ocala FL)",
      "url": "https://www.hagerty.com/marketplace/classified/1972-Chevrolet-K20/5850f864-4cbf-44be-8fb3-48736bd6317f",
      "note": "Over $50k."
    }
  ],
  "sourceStatus": {
    "checkedCleanly": [
      "Bring a Trailer (live auctions + 3 tracked refreshes)",
      "Hagerty Marketplace (Chevy K10/V10/K20, GMC K1500/K15/V1500)",
      "ClassicCars.com (1973-1987 Chevy K-10 newest + GMC)",
      "Craigslist (all 14 SW/CA regions: Phoenix, Tucson, Flagstaff, Prescott, Mohave, Yuma, Sierra Vista, Las Vegas, Albuquerque, El Paso, LA, Inland Empire, San Diego, Bakersfield)",
      "Unique Classic Cars",
      "Gateway Classic Cars (incl. Scottsdale)",
      "Vanguard Motor Sales",
      "Volo Auto Museum (full inventory list checked; filtered K10 query timed out)",
      "Streetside Classics (incl. Phoenix)",
      "Classic Car Deals",
      "Worldwide Vintage Autos",
      "B & B Auto Sales (inventory + all 7 tracked truck pages verified)",
      "Davis Auto Sales (both davisautosales.com/square_body_inventory AND davis4x4.com/custom-11)",
      "Bird Imports",
      "GR Auto Gallery",
      "Fast Lane Classic Cars",
      "Canyon State Classics (Mesa, AZ)",
      "PC Classic Cars",
      "Down South Industries",
      "Sparky's Machines",
      "Duc Auto Collection",
      "Fourbie Exchange (all 60 pages / 1,633 listings)"
    ],
    "blockedOrLimited": [
      "Barrett-Jackson 2027 Scottsdale docket (https://www.barrett-jackson.com/2027-scottsdale/docket returns 403 to urllib and JS-empty shell to WebFetch; WebSearch found no newly indexed 2027 K10/K15/V10 lots beyond the 17 already tracked)"
    ]
  }
}

with open("/workspace/k10-dashboard/dec18/exec_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("Wrote /workspace/k10-dashboard/dec18/exec_results.json successfully.")
