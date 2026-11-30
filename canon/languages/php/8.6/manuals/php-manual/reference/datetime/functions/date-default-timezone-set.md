<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/date-default-timezone-set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

date_default_timezone_set

Sets the default timezone used by all date/time functions in a script

# Description

    bool date_default_timezone_set(string $timezoneId)

`date_default_timezone_set` sets the default timezone used by all date/time functions.

Instead of using this function to set the default timezone in your script, you can also use the INI setting [date.timezone](#ini.date.timezone) to set the default timezone.

# Parameters

`timezoneId`  
The timezone identifier, like `UTC`, `Africa/Lagos`, `Asia/Hong_Kong`, or `Europe/Lisbon`. The list of valid identifiers is available in the [???](#timezones).

# Return Values

This function returns `false` if the `timezoneId` isn't valid, or `true` otherwise.

# Examples

<div class="example">

<div class="title">

Getting the default timezone

</div>

```
<?php
date_default_timezone_set('America/Los_Angeles');

$script_tz = date_default_timezone_get();
$ini_tz = ini_get('date.timezone');

if (strcmp($script_tz, $ini_tz)){
    echo 'Script timezone differs from ini-set timezone.';
} else {
    echo 'Script timezone and ini-set timezone match.';
}

    
```

</div>

# See Also

`date_default_timezone_get`, [???](#timezones)
