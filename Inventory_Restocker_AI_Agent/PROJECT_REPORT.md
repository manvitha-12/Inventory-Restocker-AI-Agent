# Inventory Restocker AI Agent — Project Report

## 1. Introduction
Inventory management requires businesses to maintain enough stock to meet customer demand without holding excessive inventory. This project implements an Inventory Restocker AI Agent that monitors stock and produces reorder recommendations.

## 2. Problem statement
Manual inventory checks can miss low-stock products and cause stockouts. The proposed agent evaluates stock levels against expected demand and supplier lead time.

## 3. Objectives
- Store and display inventory records.
- Estimate demand using average daily sales.
- Calculate reorder points and target stock.
- Identify products requiring replenishment.
- Recommend reorder quantities and suppliers.

## 4. Tools and technologies
Python, Flask, SQLite, HTML, CSS and JavaScript-free server-rendered templates.

## 5. Agent architecture
The agent follows an observe–decide–act cycle:
1. Observe: read stock, daily sales, lead time and safety buffer.
2. Decide: calculate reorder point and target stock.
3. Act: generate a reorder recommendation.
4. Record: save the decision for the dashboard.

## 6. Decision formulas
Reorder point = Average daily sales × (Lead time + Safety days)

Target stock = Average daily sales × Target stock-cover days

Reorder quantity = max(0, Target stock − Current stock)

A reorder is recommended when current stock is less than or equal to the reorder point.

## 7. Implementation
The Flask application provides an inventory dashboard. SQLite stores products and agent decisions. The InventoryAgent class evaluates each product and returns a status, demand estimate, reorder point, target stock and suggested quantity.

## 8. Testing
Unit tests cover:
- Reorder decision when stock reaches the reorder point.
- Healthy-stock decision when stock is sufficient.
- Prevention of negative reorder quantities.

## 9. Limitations
The demo uses a user-provided average daily sales value rather than learning from historical transactions. Supplier communication and actual purchase orders are not automated. Recommendations should be reviewed before purchasing.

## 10. Future enhancements
- Forecast demand from historical sales data.
- Integrate barcode scanning.
- Add supplier API and email notifications.
- Include purchase-order approval and audit logs.
- Add multi-warehouse support.

## 11. Conclusion
The Inventory Restocker AI Agent demonstrates how an intelligent decision system can support inventory management by identifying replenishment needs and calculating suggested order quantities.
