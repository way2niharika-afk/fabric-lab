# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# MARKDOWN ********************

# # Workspace-specific configuration
# The same notebook reads EnvironmentConfig's active value set in each workspace.
# All orders are synthetic and stay in memory. No secrets or external data.
# Default is deliberately unconfigured: select a value set before running.

# CELL ********************

import json
from decimal import Decimal

import notebookutils


def run_demo(config):
    environment = config.environment_name
    row_count = config.sample_row_count
    release = config.release_label
    if environment not in ("Dev-A", "Dev-B", "Integration", "Test", "Production"):
        raise ValueError("Select the workspace's active EnvironmentConfig value set before running.")
    if type(row_count) is not int or not 1 <= row_count <= 100:
        raise ValueError("EnvironmentConfig.sample_row_count must be an integer from 1 to 100.")
    if not isinstance(release, str) or not release.strip():
        raise ValueError("EnvironmentConfig.release_label must be a non-empty string.")
    orders = [{"order_id": index + 1, "amount": Decimal("25.00")} for index in range(row_count)]
    total = sum((order["amount"] for order in orders), Decimal("0.00"))
    return {
        "environment": environment,
        "release": release,
        "row_count": len(orders),
        "grand_total": str(total),
        "validation": "PASS",
    }


config = notebookutils.variableLibrary.getLibrary("EnvironmentConfig")
result = run_demo(config)
print(json.dumps(result, sort_keys=True))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

notebookutils.notebook.exit(json.dumps(result, sort_keys=True))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
