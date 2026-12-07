# Debug Log

## Debugging Techniques Used

Throughout these exercises, I used three debugging techniques:

- **Trace Forward:** Followed the execution of the program from its starting point to identify where the output became incorrect.
- **Trace Backward:** Started with an error or unexpected result and traced backward to find the source of the problem.
- **Divide & Conquer:** Separated the programs into smaller sections and tested each section independently to isolate bugs.

---

## Exercise 1 - Flask Pizza Shop

### Bug 1: Incorrect HTML form field names

**Technique:** Trace Forward

I started by examining the New Order HTML form and followed the submitted information into the Flask POST route.

I noticed that the HTML form used `order_name` and `pizza_size`, but the Flask route attempted to retrieve `name` and `size`.

Because the names didn't match, Flask returned `None` for those values.

**Solution:**

Changed the Flask request fields to match the HTML form:

- `name` → `order_name`
- `size` → `pizza_size`

### Bug 2: Incorrect enum values

**Technique:** Trace Forward

After correcting the form fields, I examined how the pizza was created.

The Pizza model expects `PizzaSize` and `CrustType` enum members, but the route was passing the submitted strings directly.

This could cause SQLAlchemy to reject the values when saving the pizza.

**Solution:**

Converted the submitted strings into their corresponding enum members using:

- `PizzaSize[pizza_size_str]`
- `CrustType[crust_type_str]`

### Bug 3: Incorrect retrieval of multiple toppings

**Technique:** Divide & Conquer

I examined the toppings checkbox inputs in the HTML form.

The form allows customers to select multiple toppings, but the Flask route used `request.form.get()`.

This only retrieves one value instead of the complete list of selected toppings.

**Solution:**

Replaced `request.form.get('toppings')` with `request.form.getlist('toppings')`.

### Bug 4: Incorrect topping attribute and selection

**Technique:** Trace Forward

I followed the topping information into the PizzaTopping model.

I discovered that the route iterated through every available topping instead of only the toppings selected by the customer.

I also discovered that the code used the attribute `topping`, while the model defines `topping_type`.

**Solution:**

Changed the loop to iterate through `toppings_list` and create each PizzaTopping using the correct `topping_type` attribute.

### Bug 5: Missing database commit

**Technique:** Trace Forward

I followed the pizza order after it was created.

The application added the pizza to the SQLAlchemy session but never committed the transaction.

As a result, the new order was not permanently saved to the database.

**Solution:**

Added `db.session.commit()` after `db.session.add(pizza)`.

### Bug 6: Incorrect redirect destination

**Technique:** Trace Backward

I followed the application after the order was submitted.

I discovered that `url_for('/')` was being used to redirect to the homepage.

However, Flask's `url_for()` expects an endpoint name rather than a URL path.

**Solution:**

Changed the redirect to `url_for('home')`.

### Expected Result

After fixing these bugs, customers should be able to submit pizza orders successfully. The orders should be saved to the database and displayed on the homepage with the correct customer name, pizza size, crust type, and selected toppings.

---

## Exercise 2 - Weather API

### Bug 1: Incorrect HTML form field names

**Technique:** Trace Forward

I examined the HTML form and followed the submitted city and units into the Flask results route.

The HTML form used `city` and `units`, but the Flask route expected `users_city` and `requested_units`.

This caused the Flask variables to receive `None`.

**Solution:**

Changed the Flask request fields to:

- `request.args.get('city')`
- `request.args.get('units')`

### Bug 2: Incorrect API request parameter

**Technique:** Trace Forward

I examined the parameters sent to OpenWeatherMap.

The application used `place` to identify the requested city.

The API expects the parameter `q` instead.

**Solution:**

Changed the parameter from `place` to `q`.

### Bug 3: Incorrect temperature JSON key

**Technique:** Trace Backward

I examined how the application retrieved the temperature from the API response.

The application attempted to access `result_json['main']['temperature']`.

The actual OpenWeatherMap response uses the key `temp`.

This would cause a KeyError when the application attempted to access the nonexistent key.

**Solution:**

Changed the temperature lookup to `result_json['main']['temp']`.

### Bug 4: Incorrect wind speed measurement label

**Technique:** Divide & Conquer

I examined the results template separately from the API request.

The application always displayed wind speed in miles per hour.

However, metric and standard API responses use meters per second.

**Solution:**

Created a helper function that determines the appropriate wind speed unit based on the selected measurement system.

Updated the results template to display the dynamically selected unit.

### Bug 5: Missing API error handling

**Technique:** Divide & Conquer

I examined what happens when the API request fails.

The original application immediately attempted to access the returned JSON without checking whether the request succeeded.

This could cause unexpected errors when the city is invalid or the API request fails.

**Solution:**

Added a request timeout, HTTP response validation, and exception handling using `requests.RequestException`.

### Bug 6: Incorrect Kelvin units value

**Technique:** Trace Forward

I followed the Kelvin radio button from the HTML form to the API request.

The form submitted `kelvin`, but OpenWeatherMap expects `standard` for Kelvin measurements.

This meant the Kelvin option would not work correctly.

**Solution:**

Changed the Kelvin radio button value from `kelvin` to `standard`.

### Expected Result

After fixing these bugs, the application should retrieve the correct city's weather and display the temperature and wind speed using the selected measurement system.

---

## Exercise 3 - Sort/Search Algorithms

### Merge Sort

### Bug 1: Incorrect comparison operator

**Technique:** Trace Forward

I followed the merge sort algorithm while examining how elements from the left and right arrays were compared.

The original code used `>` instead of `<=`.

This caused the algorithm to place larger values before smaller values.

**Solution:**

Changed the comparison to `left_side[i] <= right_side[j]` to produce ascending order.

### Bug 2: Missing increment of destination index

**Technique:** Trace Forward

I examined the loop that copies remaining elements from the left array.

The variable `k` was not incremented after copying an element.

This caused subsequent elements to overwrite the same position.

**Solution:**

Added `k += 1` inside the loop.

### Bug 3: Incorrect array index

**Technique:** Trace Backward

I examined the loop that copies remaining elements from the right array.

The original code used `right_side[i]` instead of `right_side[j]`.

This could retrieve the wrong element or cause an IndexError.

**Solution:**

Changed the array reference to `right_side[j]`.

### Bug 4: Missing increment of destination index in right-side loop

**Technique:** Trace Forward

I continued examining the right-side copying loop and discovered that `k` was also not incremented there.

This prevented the algorithm from correctly advancing through the original array.

**Solution:**

Added `k += 1` after copying each remaining element.

### Expected Result

The merge sort algorithm should correctly sort lists in ascending order, including lists containing duplicate values, empty lists, and single-element lists.

---

### Binary Search

### Bug 1: Incorrect midpoint calculation

**Technique:** Trace Forward

I examined how the binary search algorithm calculated its midpoint.

The original code used `/`, which produces a floating-point number in Python.

Array indexes must be integers, so attempting to access `arr[mid]` could produce a TypeError.

**Solution:**

Changed the calculation to `(high + low) // 2`.

### Bug 2: Incorrect loop condition

**Technique:** Trace Forward

I examined the binary search loop condition.

The original code used `while low < high`.

This caused the algorithm to stop when the two indexes became equal, potentially skipping the final element.

**Solution:**

Changed the condition to `while low <= high`.

This allows the algorithm to examine the final remaining element.

### Expected Result

The binary search algorithm should correctly return the index of an existing element in a sorted list.

If the element does not exist, it should return `-1`.

---

## Final Testing

After correcting the bugs, I tested the programs using different inputs and scenarios.

### Flask Pizza Shop
- Submitted a pizza with multiple toppings.
- Checked that the correct customer name was displayed.
- Verified that pizza size and crust type were correct.
- Verified that the order appeared on the homepage.

### Weather API
- Tested metric units.
- Tested imperial units.
- Tested standard (Kelvin) units.
- Checked the wind speed measurement labels.
- Considered invalid cities and unsuccessful API requests.

### Sorting and Searching
- Tested an unsorted list.
- Tested an already sorted list.
- Tested a reverse-sorted list.
- Tested duplicate values.
- Tested an empty list.
- Tested searching for existing and nonexistent elements.

**Conclusion:**

I used Trace Forward, Trace Backward, and Divide & Conquer to investigate the three exercises.

By examining the flow of data, checking function inputs and outputs, and isolating individual sections of code, I was able to identify and correct multiple bugs.

The corrected programs should now behave as expected and be easier to test and maintain.