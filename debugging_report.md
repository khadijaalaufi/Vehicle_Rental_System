
# Debugging Report
## Vehicle Rental Management System

### Bug 1: Incorrect Variable Name
- Error type: NameError
- Cause: The variable rental_day was used instead of rental_days.
- Detection: Python displayed a NameError during execution.
- Solution: Corrected the variable name to rental_days.
- Expected result: The correct rental cost of 51 OMR.

### Bug 2: Incorrect Data Type
- Error type: Logical Error
- Cause: The daily rental rate was stored as a string.
- Detection: The program returned 171717 instead of 51.
- Solution: Converted the daily rate into a float.
- Expected result: The correct rental cost of 51.0 OMR.

### Bug 3: Division by Zero
- Error type: ZeroDivisionError
- Cause: The total rental cost was divided by zero rental days.
- Detection: Python displayed a ZeroDivisionError.
- Solution: Added a condition to ensure rental days are greater than zero.
- Expected result: Invalid rental durations are handled safely.

### Conclusion
Debugging helped identify and correct errors in the system.
Exception handling and logging were also implemented to
improve system reliability and error detection.
