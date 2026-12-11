# Numerical Differentiation Using Finite Differences

## Overview

This project implements numerical differentiation using two forward finite difference methods:

1. **First-Order Forward Difference**
2. **Second-Order Forward Difference**

The program estimates the first derivative of a function at given points using its function values, without requiring an analytical expression for the derivative.

The implementation is written entirely in Python, without external numerical libraries such as NumPy or SciPy.

## Mathematical Background

Numerical differentiation approximates the derivative of a function using its values at a set of discrete, equally spaced points.

Let the points be:

<p align="center">x₀, x₁, ..., xₙ</p>

where the spacing between consecutive points is constant and denoted by **h**:

<p align="center">h = xᵢ₊₁ − xᵢ</p>

Let the corresponding function values be:

<p align="center">f(x₀), f(x₁), ..., f(xₙ)</p>

### 1. First-Order Forward Difference

The first-order forward difference approximation is obtained using two consecutive function values:

<p align="center">f′(xᵢ) ≈ [f(xᵢ₊₁) − f(xᵢ)] / h</p>

This method uses the difference between consecutive function values to estimate the derivative at the beginning of each interval.

### 2. Second-Order Forward Difference

The second-order forward difference approximation uses the first and second forward differences.

First, the forward differences are calculated as:

<p align="center">Δfᵢ = f(xᵢ₊₁) − f(xᵢ)</p>

The second forward differences are then calculated as:

<p align="center">Δ²fᵢ = Δfᵢ₊₁ − Δfᵢ</p>

Using these differences, the second-order approximation is:

<p align="center">f′(xᵢ) ≈ [Δfᵢ − (1/2)Δ²fᵢ] / h</p>

This approximation incorporates additional function values and generally provides better accuracy than the first-order method for sufficiently smooth functions and small step sizes.

## Implementation

The project includes the following main components:

- Input validation to ensure that at least three points are provided.
- Verification that the number of points matches the number of information rows.
- Checking that all point coordinates and function values are finite.
- Verification that the points are equally spaced.
- Calculation of first and second forward differences.
- Implementation of first-order forward difference approximations.
- Implementation of second-order forward difference approximations.
- Support for additional information in each input row, while using only the first value as the function value.
- An interactive mode for entering points and function information.
- Predefined tests to verify the numerical results and input validation.

The program returns **n − 1 first-order estimates** and **n − 2 second-order estimates** for a set of n points.

## How to Run

Make sure Python 3 is installed. No external libraries are required.

Clone the repository and navigate to the project directory.

### Interactive Mode

Run:

```bash
python main.py
```

The program asks for:

1. The number of points.
2. The coordinates of all points, entered on one line and separated by spaces.
3. The function information for each point, entered separately.

For example:

```text
Please enter the number of points: 4
Please enter all point coordinates on one line, separated by spaces:
Points: 0 1 2 3

Enter the information for each point, one line at a time:
Information for point 0 (x = 0): 0
Information for point 1 (x = 1): 1
Information for point 2 (x = 2): 4
Information for point 3 (x = 3): 9
```

The program then displays the entered points and function information, followed by the first-order and second-order derivative approximations at their corresponding points.

### Running the Tests

To run the predefined tests, use:

```bash
python main.py --test
```

The tests include:

- **Test 1:** Numerical differentiation of f(x) = x² with a step size of 1.
- **Test 2:** Numerical differentiation of f(x) = x² with a step size of 0.5.
- **Test 3:** Verification that additional information in each input row is ignored when calculating derivatives.
- **Test 4:** Input validation to ensure that unequally spaced points are rejected.

For each test, the program displays the input data, calculated derivative approximations, expected results, and the test outcome.

The final summary indicates whether all tests passed successfully.

## What I Learned

I implemented this project entirely from scratch in Python, without relying on external numerical libraries. Through this project, I gained practical experience with:

- Understanding the mathematical foundations of numerical differentiation.
- Implementing first-order and second-order forward difference methods.
- Calculating forward differences and using them to approximate derivatives.
- Understanding how the step size affects numerical approximations.
- Validating input data and handling invalid numerical inputs.
- Comparing calculated approximations with expected analytical results.
- Designing predefined tests to verify both numerical accuracy and input validation.
