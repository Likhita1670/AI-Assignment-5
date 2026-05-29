# Bayesian Network using pgmpy

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Create Network Structure

model = DiscreteBayesianNetwork([
    ("Weather", "Traffic"),
    ("Traffic", "Late")
])

# Probability of Weather

cpd_weather = TabularCPD(
    variable="Weather",
    variable_card=2,
    values=[
        [0.7],  # Sunny
        [0.3]   # Rainy
    ],
    state_names={
        "Weather": ["Sunny", "Rainy"]
    }
)

# Probability of Traffic given Weather

cpd_traffic = TabularCPD(
    variable="Traffic",
    variable_card=2,
    values=[
        [0.8, 0.3],  # Low Traffic
        [0.2, 0.7]   # High Traffic
    ],
    evidence=["Weather"],
    evidence_card=[2],
    state_names={
        "Traffic": ["Low", "High"],
        "Weather": ["Sunny", "Rainy"]
    }
)

# Probability of being Late given Traffic

cpd_late = TabularCPD(
    variable="Late",
    variable_card=2,
    values=[
        [0.9, 0.4],  # Not Late
        [0.1, 0.6]   # Late
    ],
    evidence=["Traffic"],
    evidence_card=[2],
    state_names={
        "Late": ["No", "Yes"],
        "Traffic": ["Low", "High"]
    }
)

# Add CPDs

model.add_cpds(
    cpd_weather,
    cpd_traffic,
    cpd_late
)

# Verify Model

print("Model Valid:", model.check_model())

# Inference Engine

infer = VariableElimination(model)

# Query 1

print("\nProbability of being Late if Weather is Rainy:")

result = infer.query(
    variables=["Late"],
    evidence={
        "Weather": "Rainy"
    }
)

print(result)

# Query 2

print("\nProbability of Traffic if Weather is Sunny:")

result = infer.query(
    variables=["Traffic"],
    evidence={
        "Weather": "Sunny"
    }
)

print(result)
