<!-- Source: PHP Documentation, php/doc-en, reference/calendar/functions/jddayofweek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

jddayofweek

Returns the day of the week

# Description

    int jddayofweek(int $julian_day, [int $mode = CAL_DOW_DAYNO])

Returns the day of the week. Can return a string or an integer depending on the mode.

# Parameters

`julian_day`  
A julian day number as integer

`mode`  
| Mode | Meaning |
|----|----|
| 0 (Default) | Return the day number as an int (0=Sunday, 1=Monday, etc) |
| 1 | Returns string containing the day of week (English-Gregorian) |
| 2 | Return a string containing the abbreviated day of week (English-Gregorian) |

Calendar week modes

# Return Values

The gregorian weekday as either an integer or string.
