
import math
import sys


TOLERANCE = 1e-9


def validate_inputs(points, point_information):
    """Check that the input data is suitable for numerical differentiation."""

    if len(points) < 3:
        raise ValueError("At least three points are required.")

    if len(points) != len(point_information):
        raise ValueError(
            "The number of points must match the number of information rows."
        )

    if not all(math.isfinite(x) for x in points):
        raise ValueError("All point coordinates must be finite numbers.")

    for i, info in enumerate(point_information):
        if len(info) == 0:
            raise ValueError(f"No function value was entered for point {i}.")

        if not math.isfinite(info[0]):
            raise ValueError(f"The function value at point {i} must be finite.")

    # Calculate the spacing between the first two points.
    step_size = points[1] - points[0]

    if math.isclose(step_size, 0.0, abs_tol=1e-12):
        raise ValueError("Consecutive points must be different.")

    # Check that all consecutive points have the same spacing.
    for i in range(1, len(points) - 1):
        current_spacing = points[i + 1] - points[i]

        if not math.isclose(
            current_spacing,
            step_size,
            rel_tol=TOLERANCE,
            abs_tol=TOLERANCE
        ):
            raise ValueError("The points must be equally spaced.")

    return step_size


def calculate_forward_differences(function_values):
    """Calculate the first and second forward differences."""

    first_differences = []
    second_differences = []

    for i in range(len(function_values) - 1):
        difference = function_values[i + 1] - function_values[i]
        first_differences.append(difference)

    for i in range(len(first_differences) - 1):
        difference = first_differences[i + 1] - first_differences[i]
        second_differences.append(difference)

    return first_differences, second_differences


def calculate_first_order_derivatives(first_differences, step_size):
    """Calculate first-order forward difference approximations."""

    derivative_estimates = []

    for difference in first_differences:
        derivative = difference / step_size
        derivative_estimates.append(derivative)

    return derivative_estimates


def calculate_second_order_derivatives(
    first_differences, second_differences, step_size
):
    """Calculate second-order forward difference approximations."""

    derivative_estimates = []

    for i in range(len(second_differences)):
        derivative = (
            first_differences[i] - second_differences[i] / 2
        ) / step_size

        derivative_estimates.append(derivative)

    return derivative_estimates


def calculate_derivatives(points, point_information):
    """Calculate both first-order and second-order derivative estimates."""

    step_size = validate_inputs(points, point_information)

    # The first value in each information row is treated as f(x).
    function_values = [info[0] for info in point_information]

    first_differences, second_differences = (
        calculate_forward_differences(function_values)
    )

    first_order_estimates = calculate_first_order_derivatives(
        first_differences, step_size
    )

    second_order_estimates = calculate_second_order_derivatives(
        first_differences, second_differences, step_size
    )

    return first_order_estimates, second_order_estimates


def run_interactive():
    """Read user input and display the derivative approximations."""

    try:
        number_of_points = int(input("Please enter the number of points: "))

        if number_of_points < 3:
            print("At least three points are required.")
            return

        print("Please enter all point coordinates on one line, separated by spaces:")
        points = [float(value) for value in input("Points: ").split()]

        if len(points) != number_of_points:
            print(
                f"You specified {number_of_points} points, "
                f"but entered {len(points)} coordinates."
            )
            return

        point_information = []

        print(
            "Enter the information for each point, "
            "one line at a time, starting from the first point."
        )

        for i in range(number_of_points):
            values = input(f"Information for point {i} (x = {points[i]}): ")
            information_row = [float(value) for value in values.split()]
            point_information.append(information_row)

        print("\nThe points are:", points)
        print("The function information is:", point_information)

        first_order, second_order = calculate_derivatives(
            points, point_information
        )

        print("\nFirst-order forward difference approximations:")
        for i, derivative in enumerate(first_order):
            print(f"f'({points[i]}) ≈ {derivative}")

        print("\nSecond-order forward difference approximations:")
        for i, derivative in enumerate(second_order):
            print(f"f'({points[i]}) ≈ {derivative}")

    except ValueError as error:
        print(f"Invalid input: {error}")




def run_tests():
    """Run predefined tests and display their results."""

    def display_test_results(
        test_name, points, point_information,
        first_order, second_order,
        expected_first_order, expected_second_order
    ):
        print(f"\n{'=' * 60}")
        print(test_name)
        print(f"{'=' * 60}")

        print("\nInput:")
        print("Points:", points)
        print("Function values:", [info[0] for info in point_information])

        print("\nFirst-order forward difference approximations:")
        for i, derivative in enumerate(first_order):
            print(
                f"At x = {points[i]}: "
                f"Calculated = {derivative:.6f}, "
                f"Expected = {expected_first_order[i]:.6f}"
            )

        print("\nSecond-order forward difference approximations:")
        for i, derivative in enumerate(second_order):
            print(
                f"At x = {points[i]}: "
                f"Calculated = {derivative:.6f}, "
                f"Expected = {expected_second_order[i]:.6f}"
            )

        first_order_passed = all(
            math.isclose(actual, expected, abs_tol=1e-9)
            for actual, expected in zip(first_order, expected_first_order)
        )

        second_order_passed = all(
            math.isclose(actual, expected, abs_tol=1e-9)
            for actual, expected in zip(second_order, expected_second_order)
        )

        print("\nTest result:")
        print("First-order method:", "PASSED" if first_order_passed else "FAILED")
        print("Second-order method:", "PASSED" if second_order_passed else "FAILED")

        return first_order_passed and second_order_passed

    all_tests_passed = True

    # Test 1: f(x) = x^2, with a step size of 1.
    points = [0, 1, 2, 3]
    point_information = [[0], [1], [4], [9]]

    expected_first_order = [1, 3, 5]
    expected_second_order = [0, 2]

    first_order, second_order = calculate_derivatives(
        points, point_information
    )

    all_tests_passed &= display_test_results(
        "Test 1: f(x) = x^2, step size = 1",
        points, point_information,
        first_order, second_order,
        expected_first_order, expected_second_order
    )

    # Test 2: f(x) = x^2, with a step size of 0.5.
    points = [0, 0.5, 1, 1.5]
    point_information = [[0], [0.25], [1], [2.25]]

    expected_first_order = [0.5, 1.5, 2.5]
    expected_second_order = [0, 1]

    first_order, second_order = calculate_derivatives(
        points, point_information
    )

    all_tests_passed &= display_test_results(
        "Test 2: f(x) = x^2, step size = 0.5",
        points, point_information,
        first_order, second_order,
        expected_first_order, expected_second_order
    )

    # Test 3: Additional information in each row is ignored.
    points = [0, 1, 2]
    point_information = [[0, 100], [1, 200], [4, 300]]

    expected_first_order = [1, 3]
    expected_second_order = [0]

    first_order, second_order = calculate_derivatives(
        points, point_information
    )

    all_tests_passed &= display_test_results(
        "Test 3: Additional information in input rows",
        points, point_information,
        first_order, second_order,
        expected_first_order, expected_second_order
    )

    # Test 4: Unequally spaced points should be rejected.
    print(f"\n{'=' * 60}")
    print("Test 4: Input validation for unequally spaced points")
    print(f"{'=' * 60}")

    try:
        calculate_derivatives(
            [0, 1, 3],
            [[0], [1], [9]]
        )
        print("FAILED: Unequally spaced points were accepted.")
        all_tests_passed = False

    except ValueError as error:
        print("PASSED: Invalid input was correctly rejected.")
        print("Error message:", error)

    print(f"\n{'=' * 60}")
    print("FINAL TEST SUMMARY")
    print(f"{'=' * 60}")
    print(
        "Overall result:",
        "ALL TESTS PASSED" if all_tests_passed else "SOME TESTS FAILED"
    )




if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
    else:
        run_interactive()
