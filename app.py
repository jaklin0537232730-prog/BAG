<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <style>
        .product-card {
            width: 250px;
            border: 1px solid #ddd;
            padding: 15px;
            text-align: center;
            font-family: Arial, sans-serif;
            transition: 0.3s;
        }
        .product-card:hover {
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        .product-image {
            width: 100%;
            height: 200px;
            background-color: #f9f9f9;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #888;
        }
        .brand { color: #888; font-size: 0.9em; margin-top: 10px; }
        .price { font-weight: bold; color: #b12704; font-size: 1.2em; }
        .buy-btn {
            background-color: #000;
            color: white;
            border: none;
            padding: 10px 20px;
            cursor: pointer;
            margin-top: 10px;
        }
    </style>
</head>
<body>

<div class="product-card">
    <div class="product-image">תמונת התיק</div>
    <div class="brand">GUCCI</div>
    <h3>תיק עור קלאסי</h3>
    <p class="price">₪4,500</p>
    <button class="buy-btn">הוספה לסל</button>
</div>

</body>
</html>
