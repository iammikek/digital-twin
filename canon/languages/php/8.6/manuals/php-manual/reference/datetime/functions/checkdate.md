<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/checkdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

checkdate

Validate a Gregorian date

# Description

    bool checkdate(int $month, int $day, int $year)

Checks the validity of the date formed by the arguments. A date is considered valid if each parameter is properly defined.

# Parameters

`month`  
The month is between 1 and 12 inclusive.

`day`  
The day is within the allowed number of days for the given `month`. Leap `year`s are taken into consideration.

`year`  
The year is between 1 and 32767 inclusive.

# Return Values

Returns `true` if the date given is valid; otherwise returns `false`.

# Examples

<div class="example">

<div class="title">

`checkdate` example

</div>

```
<?php
var_dump(checkdate(12, 31, 2000));
var_dump(checkdate(2, 29, 2001));

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

`mktime`, `strtotime`
