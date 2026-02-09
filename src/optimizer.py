from pulp import LpProblem, LpMinimize, LpVariable, lpSum
def run_logistics_optimization(warehouses, regions, demand_forecast):
    # Setup the Optimization Problem 
    prob = LpProblem("Minimize_Logistics_Cost", LpMinimize)

    # Decision Variables: Amount to ship from Warehouse to Region
    routes = [(w, r) for w in warehouses for r in regions]
    vars = LpVariable.dicts("Route", (warehouses, regions), lowBound=0, cat='Integer')
    # Mock shipping costs per unit (In a real MNC, this comes from a database)
    costs = {w: {r: 12 for r in regions} for w in warehouses}

    # Objective Function: Total Shipping Cost
    prob += lpSum([vars[w][r] * costs[w][r] for (w, r) in routes])

    # Constraint: Must meet the predicted demand for each region
    for r in regions:
        prob +=lpSum([vars[w][r] for w in warehouses]) >= demand_forecast[r]
        prob.solve()

        # Format the results for the dashboard
        return {f"{w} to {r}": vars[w][r].varValue for (w, r) in routes if vars[w][r].varValue > 0}
    
