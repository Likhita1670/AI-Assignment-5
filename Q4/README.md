# Bayesian Network Using pgmpy

## Objective

To explore Bayesian Network modelling, problem representation, and inferencing using the pgmpy tool.

## Tool Used

* pgmpy (Python library for Bayesian Networks)

## Problem Chosen

Weather → Traffic → Late

* Weather affects Traffic.
* Traffic affects whether a student is Late.

## Inference Method

Variable Elimination

## Results

* Given Rainy Weather:

  * P(Late = Yes) = 0.45
  * P(Late = No) = 0.55

* Given Sunny Weather:

  * P(Traffic = Low) = 0.80
  * P(Traffic = High) = 0.20

## Other Tools Explored

* GeNIe Modeler
* Netica
* pyAgrum

## Conclusion

The Bayesian Network was successfully modelled and inference was performed using pgmpy to predict probabilities under uncertain conditions.

