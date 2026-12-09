
from flask import Flask, render_template, request, redirect, url_for, flash

from agent import InventoryAgent
from database import (
    init_db,
    get_inventory,
    add_product,
    update_stock,
    get_decisions,
    save_decision
)

app = Flask(__name__)
app.secret_key = "inventory-restocker-secret-key"

# Initialize database and AI agent
init_db()
agent = InventoryAgent()


# ==========================================
# 1. HOME / DASHBOARD ROUTE
# ==========================================

@app.route("/")
def dashboard():

    inventory = get_inventory()
    decisions = get_decisions()

    # Calculate dashboard statistics
    stats = {
        "products": len(inventory),

        "low_stock": sum(
            1 for p in inventory
            if p["current_stock"] <= (
                p["daily_sales"] *
                (p["lead_time"] + p["safety_days"])
            )
        ),

        "total_units": sum(
            p["current_stock"] for p in inventory
        ),

        "recommended_orders": sum(
            1 for d in decisions
            if d["status"] == "REORDER"
        )
    }

    return render_template(
        "index.html",
        inventory=inventory,
        decisions=decisions,
        stats=stats
    )


# ==========================================
# 2. RUN INVENTORY RESTOCKER AI AGENT
# ==========================================

@app.route("/run-agent", methods=["POST"])
def run_agent():

    products = get_inventory()
    reorder_count = 0

    for product in products:

        # AI agent analyzes each product
        decision = agent.evaluate(product)

        # Save agent decision in database
        save_decision(
            product["id"],
            decision
        )

        if decision["status"] == "REORDER":
            reorder_count += 1

    flash(
        f"AI analysis completed! {reorder_count} products need restocking.",
        "success"
    )

    return redirect(url_for("dashboard"))


# ==========================================
# 3. ADD NEW PRODUCT
# ==========================================

@app.route("/add-product", methods=["POST"])
def add():

    try:

        name = request.form["name"].strip()
        current_stock = int(request.form["current_stock"])
        daily_sales = int(request.form["daily_sales"])
        lead_time = int(request.form["lead_time"])
        safety_days = int(request.form["safety_days"])
        target_days = int(request.form["target_days"])
        supplier = request.form["supplier"].strip()

        if not name or not supplier:
            raise ValueError("Name and supplier are required")

        if (
            min(current_stock, daily_sales, safety_days, target_days) < 0
            or lead_time < 1
            or target_days < 1
        ):
            raise ValueError("Invalid product values")

        add_product(
            name,
            current_stock,
            daily_sales,
            lead_time,
            safety_days,
            target_days,
            supplier
        )

        flash(
            "Product added successfully!",
            "success"
        )

    except (ValueError, KeyError):
        flash(
            "Invalid input. Please check product details.",
            "error"
        )

    return redirect(url_for("dashboard"))


# ==========================================
# 4. RESTOCK / UPDATE INVENTORY
# ==========================================

@app.route("/restock/<int:product_id>", methods=["POST"])
def restock(product_id):

    try:

        quantity = int(request.form["quantity"])

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        update_stock(
            product_id,
            quantity
        )

        flash(
            f"Inventory successfully updated by {quantity} units!",
            "success"
        )

    except (ValueError, KeyError):
        flash(
            "Please enter a valid restocking quantity.",
            "error"
        )

    return redirect(url_for("dashboard"))


# ==========================================
# 5. APPLICATION STARTING POINT
# ==========================================

if __name__ == "__main__":

    print("====================================")
    print(" INVENTORY RESTOCKER AI AGENT")
    print("====================================")
    print("AI Agent is starting...")
    print("Dashboard: http://127.0.0.1:5000")
    print("====================================")

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
