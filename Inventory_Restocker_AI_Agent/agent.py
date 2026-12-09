class InventoryAgent:
    """
    A goal-directed inventory agent.
    It observes stock and sales, estimates demand, evaluates risk,
    and recommends a reorder quantity.
    """

    def evaluate(self, product):
        daily_sales = max(0, product["daily_sales"])
        lead_time = max(1, product["lead_time"])
        safety_days = max(0, product["safety_days"])
        target_days = max(lead_time + safety_days, product["target_days"])

        # Simple demand forecast: recent average daily sales supplied in the inventory record.
        forecast_daily_demand = daily_sales
        reorder_point = round(forecast_daily_demand * (lead_time + safety_days))
        target_stock = round(forecast_daily_demand * target_days)
        current_stock = product["current_stock"]
        reorder_quantity = max(0, target_stock - current_stock)

        if current_stock <= reorder_point:
            status = "REORDER"
            reason = (
                f"Current stock ({current_stock}) is at or below the reorder point "
                f"({reorder_point}). Estimated demand during lead time plus safety "
                f"buffer is {reorder_point} units."
            )
        else:
            status = "HEALTHY"
            reason = (
                f"Stock is above the reorder point ({reorder_point}). "
                "No reorder is currently required."
            )

        return {
            "status": status,
            "forecast_daily_demand": forecast_daily_demand,
            "reorder_point": reorder_point,
            "target_stock": target_stock,
            "reorder_quantity": reorder_quantity if status == "REORDER" else 0,
            "reason": reason,
            "supplier": product["supplier"]
        }
